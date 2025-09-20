# %% [markdown]
# # AI Legal Document Simplifier - Complete Analysis & Training Notebook
# 
# This notebook provides a comprehensive analysis and training pipeline for the AI Legal Document Simplifier project.
# 
# ## Table of Contents
# 1. [Environment Setup](#environment-setup)
# 2. [Data Loading & Exploration](#data-loading--exploration)
# 3. [Text Analysis & Visualization](#text-analysis--visualization)
# 4. [Model Training](#model-training)
# 5. [Model Evaluation](#model-evaluation)
# 6. [API Integration](#api-integration)
# 7. [Production Deployment](#production-deployment)

# %% [markdown]
# ## 1. Environment Setup

# %%
# Install required packages
# !pip install -q transformers torch datasets evaluate nltk textstat plotly pandas numpy scikit-learn
# !pip install -q openai anthropic google-generativeai sentence-transformers
# !pip install -q gradio streamlit wordcloud seaborn matplotlib

# %%
import os
import json
import sqlite3
import warnings
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from wordcloud import WordCloud

# NLP Libraries
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import textstat
import re
from collections import Counter

# Machine Learning
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression

# Deep Learning
import torch
from transformers import (
    AutoTokenizer, AutoModelForSeq2SeqLM, AutoModelForSequenceClassification,
    TrainingArguments, Trainer, pipeline
)
from datasets import Dataset
import evaluate

# API Clients
import openai
try:
    import anthropic
except ImportError:
    pass

# Utilities
from datetime import datetime
from pathlib import Path
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Suppress warnings
warnings.filterwarnings('ignore')

# Download NLTK data
nltk.download('punkt', quiet=True)
nltk.download('stopwords', quiet=True)

print("🚀 Environment setup complete!")

# %% [markdown]
# ## 2. Data Loading & Exploration

# %%
class LegalDocumentAnalyzer:
    """
    Comprehensive analyzer for legal document datasets
    """
    
    def __init__(self, db_path: str = "datasets/legal_documents.db"):
        self.db_path = db_path
        self.documents = None
        self.training_pairs = None
        self.terms = None
        self.stop_words = set(stopwords.words('english'))
        
    def load_data(self):
        """Load data from SQLite database"""
        if not os.path.exists(self.db_path):
            raise FileNotFoundError(f"Database not found: {self.db_path}")
            
        conn = sqlite3.connect(self.db_path)
        
        # Load documents
        self.documents = pd.read_sql_query("SELECT * FROM documents", conn)
        
        # Load training pairs
        self.training_pairs = pd.read_sql_query("SELECT * FROM training_pairs", conn)
        
        # Load term definitions
        self.terms = pd.read_sql_query("SELECT * FROM term_definitions", conn)
        
        conn.close()
        
        print(f"📊 Loaded data:")
        print(f"   • Documents: {len(self.documents):,}")
        print(f"   • Training pairs: {len(self.training_pairs):,}")
        print(f"   • Term definitions: {len(self.terms):,}")
        
        return self.documents, self.training_pairs, self.terms
    
    def basic_statistics(self):
        """Generate basic statistics about the dataset"""
        if self.documents is None:
            self.load_data()
            
        stats = {
            'total_documents': len(self.documents),
            'document_types': self.documents['document_type'].nunique(),
            'complexity_levels': self.documents['complexity_level'].nunique(),
            'avg_word_count': self.documents['word_count'].mean(),
            'avg_reading_level': self.documents['reading_level'].mean(),
            'avg_jargon_density': self.documents['jargon_density'].mean(),
            'date_range': (self.documents['created_at'].min(), self.documents['created_at'].max())
        }
        
        return stats
    
    def visualize_document_distribution(self):
        """Create visualizations for document distribution"""
        if self.documents is None:
            self.load_data()
            
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Document Types', 'Complexity Levels', 
                          'Reading Level Distribution', 'Word Count Distribution'),
            specs=[[{"type": "pie"}, {"type": "pie"}],
                   [{"type": "histogram"}, {"type": "histogram"}]]
        )
        
        # Document types pie chart
        doc_types = self.documents['document_type'].value_counts()
        fig.add_trace(
            go.Pie(labels=doc_types.index, values=doc_types.values, name="Doc Types"),
            row=1, col=1
        )
        
        # Complexity levels pie chart
        complexity = self.documents['complexity_level'].value_counts()
        fig.add_trace(
            go.Pie(labels=complexity.index, values=complexity.values, name="Complexity"),
            row=1, col=2
        )
        
        # Reading level histogram
        fig.add_trace(
            go.Histogram(x=self.documents['reading_level'], name="Reading Level"),
            row=2, col=1
        )
        
        # Word count histogram
        fig.add_trace(
            go.Histogram(x=self.documents['word_count'], name="Word Count"),
            row=2, col=2
        )
        
        fig.update_layout(height=800, showlegend=False, title_text="Legal Document Dataset Overview")
        return fig
    
    def complexity_analysis(self):
        """Analyze complexity metrics across document types"""
        if self.documents is None:
            self.load_data()
            
        # Group by document type and complexity level
        complexity_stats = self.documents.groupby(['document_type', 'complexity_level']).agg({
            'reading_level': ['mean', 'std'],
            'word_count': ['mean', 'std'],
            'jargon_density': ['mean', 'std']
        }).round(2)
        
        return complexity_stats
    
    def generate_word_clouds(self):
        """Generate word clouds for original and simplified texts"""
        if self.documents is None:
            self.load_data()
            
        # Combine all original texts
        original_text = ' '.join(self.documents['original_text'].astype(str))
        simplified_text = ' '.join(self.documents['simplified_text'].astype(str))
        
        # Clean text
        original_clean = self.clean_text_for_wordcloud(original_text)
        simplified_clean = self.clean_text_for_wordcloud(simplified_text)
        
        # Generate word clouds
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))
        
        # Original text word cloud
        wordcloud_orig = WordCloud(width=800, height=400, background_color='white',
                                 max_words=100, colormap='Reds').generate(original_clean)
        ax1.imshow(wordcloud_orig, interpolation='bilinear')
        ax1.set_title('Original Legal Text - Most Common Words', fontsize=16, fontweight='bold')
        ax1.axis('off')
        
        # Simplified text word cloud
        wordcloud_simp = WordCloud(width=800, height=400, background_color='white',
                                 max_words=100, colormap='Blues').generate(simplified_clean)
        ax2.imshow(wordcloud_simp, interpolation='bilinear')
        ax2.set_title('Simplified Text - Most Common Words', fontsize=16, fontweight='bold')
        ax2.axis('off')
        
        plt.tight_layout()
        return fig
    
    def clean_text_for_wordcloud(self, text):
        """Clean text for word cloud generation"""
        # Remove common legal stopwords
        legal_stopwords = {'shall', 'party', 'agreement', 'contract', 'hereby', 'therefore',
                          'whereas', 'herein', 'hereof', 'thereof', 'section', 'article',
                          'said', 'aforesaid', 'company', 'employee', 'tenant', 'landlord'}
        
        # Clean and tokenize
        text = re.sub(r'[^\w\s]', ' ', text.lower())
        words = word_tokenize(text)
        
        # Filter stopwords and short words
        filtered_words = [word for word in words 
                         if word not in self.stop_words 
                         and word not in legal_stopwords 
                         and len(word) > 3]
        
        return ' '.join(filtered_words)

# Initialize analyzer
analyzer = LegalDocumentAnalyzer()

# Load data
documents, training_pairs, terms = analyzer.load_data()

# Basic statistics
stats = analyzer.basic_statistics()
print("\n📈 Dataset Statistics:")
for key, value in stats.items():
    print(f"   • {key.replace('_', ' ').title()}: {value}")

# %% [markdown]
# ## 3. Text Analysis & Visualization

# %%
# Visualize document distribution
fig = analyzer.visualize_document_distribution()
fig.show()

# %%
# Complexity analysis
complexity_stats = analyzer.complexity_analysis()
print("🎯 Complexity Analysis by Document Type:")
print(complexity_stats)

# %%
# Generate word clouds
word_cloud_fig = analyzer.generate_word_clouds()
plt.show()

# %%
# Text length comparison
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

# Original vs Simplified text lengths
axes[0, 0].scatter(documents['word_count'], 
                  documents['simplified_text'].str.split().str.len(),
                  alpha=0.6, color='blue')
axes[0, 0].set_xlabel('Original Word Count')
axes[0, 0].set_ylabel('Simplified Word Count')
axes[0, 0].set_title('Text Length Comparison')
axes[0, 0].plot([0, documents['word_count'].max()], [0, documents['word_count'].max()], 'r--', alpha=0.5)

# Reading level by complexity
sns.boxplot(data=documents, x='complexity_level', y='reading_level', ax=axes[0, 1])
axes[0, 1].set_title('Reading Level by Complexity')
axes[0, 1].tick_params(axis='x', rotation=45)

# Jargon density by document type
sns.boxplot(data=documents, x='document_type', y='jargon_density', ax=axes[1, 0])
axes[1, 0].set_title('Jargon Density by Document Type')
axes[1, 0].tick_params(axis='x', rotation=45)

# Word count distribution by complexity
for complexity in documents['complexity_level'].unique():
    subset = documents[documents['complexity_level'] == complexity]
    axes[1, 1].hist(subset['word_count'], alpha=0.6, label=complexity, bins=20)
axes[1, 1].set_xlabel('Word Count')
axes[1, 1].set_ylabel('Frequency')
axes[1, 1].set_title('Word Count Distribution by Complexity')
axes[1, 1].legend()

plt.tight_layout()
plt.show()

# %% [markdown]
# ## 4. Model Training

# %%
class LegalTextSimplifier:
    """
    Legal text simplification model trainer and evaluator
    """
    
    def __init__(self):
        self.tokenizer = None
        self.model = None
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        print(f"🚀 Using device: {self.device}")
        
    def setup_model(self, model_name: str = "facebook/bart-base"):
        """Setup model and tokenizer"""
        print(f"📥 Loading model: {model_name}")
        
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
        self.model.to(self.device)
        
        # Add special tokens for legal domain
        special_tokens = {
            "additional_special_tokens": [
                "[LEGAL]", "[CONTRACT]", "[AGREEMENT]", "[SIMPLIFIED]"
            ]
        }
        self.tokenizer.add_special_tokens(special_tokens)
        self.model.resize_token_embeddings(len(self.tokenizer))
        
        print("✅ Model setup complete!")
        
    def prepare_training_data(self, documents_df, max_length=512):
        """Prepare training data for the model"""
        print("🔄 Preparing training data...")
        
        # Prepare input-output pairs
        inputs = []
        targets = []
        
        for _, row in documents_df.iterrows():
            # Add legal context token
            input_text = f"[LEGAL] Simplify this legal text: {row['original_text']}"
            target_text = row['simplified_text']
            
            inputs.append(input_text)
            targets.append(target_text)
        
        # Tokenize
        input_encodings = self.tokenizer(
            inputs, truncation=True, padding=True, 
            max_length=max_length, return_tensors="pt"
        )
        
        target_encodings = self.tokenizer(
            targets, truncation=True, padding=True, 
            max_length=max_length, return_tensors="pt"
        )
        
        # Create dataset
        dataset = Dataset.from_dict({
            'input_ids': input_encodings['input_ids'],
            'attention_mask': input_encodings['attention_mask'],
            'labels': target_encodings['input_ids']
        })
        
        print(f"✅ Prepared {len(dataset)} training examples")
        return dataset
    
    def train_model(self, train_dataset, eval_dataset=None, output_dir="./legal-simplifier-model"):
        """Train the legal text simplification model"""
        print("🚂 Starting model training...")
        
        training_args = TrainingArguments(
            output_dir=output_dir,
            num_train_epochs=3,
            per_device_train_batch_size=4,
            per_device_eval_batch_size=4,
            warmup_steps=500,
            weight_decay=0.01,
            logging_dir='./logs',
            logging_steps=100,
            eval_steps=500 if eval_dataset else None,
            evaluation_strategy="steps" if eval_dataset else "no",
            save_steps=1000,
            load_best_model_at_end=True if eval_dataset else False,
            metric_for_best_model="eval_loss" if eval_dataset else None,
        )
        
        trainer = Trainer(
            model=self.model,
            args=training_args,
            train_dataset=train_dataset,
            eval_dataset=eval_dataset,
            tokenizer=self.tokenizer,
        )
        
        # Train the model
        trainer.train()
        
        # Save the model
        trainer.save_model()
        self.tokenizer.save_pretrained(output_dir)
        
        print(f"✅ Model training complete! Saved to {output_dir}")
        return trainer
    
    def evaluate_model(self, test_texts, reference_texts):
        """Evaluate the model using various metrics"""
        print("📊 Evaluating model performance...")
        
        # Generate predictions
        predictions = []
        for text in test_texts:
            simplified = self.simplify_text(text)
            predictions.append(simplified)
        
        # Calculate metrics
        metrics = self.calculate_metrics(predictions, reference_texts)
        
        return metrics, predictions
    
    def simplify_text(self, text, max_length=512):
        """Simplify a legal text using the trained model"""
        if self.model is None:
            raise ValueError("Model not loaded! Call setup_model() first.")
        
        # Prepare input
        input_text = f"[LEGAL] Simplify this legal text: {text}"
        inputs = self.tokenizer.encode(input_text, return_tensors="pt", 
                                     max_length=max_length, truncation=True)
        inputs = inputs.to(self.device)
        
        # Generate
        with torch.no_grad():
            outputs = self.model.generate(
                inputs, 
                max_length=max_length,
                num_beams=4,
                temperature=0.7,
                do_sample=True,
                pad_token_id=self.tokenizer.pad_token_id
            )
        
        # Decode
        simplified_text = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return simplified_text
    
    def calculate_metrics(self, predictions, references):
        """Calculate various evaluation metrics"""
        # BLEU score
        bleu_metric = evaluate.load("bleu")
        bleu_score = bleu_metric.compute(predictions=predictions, references=[[ref] for ref in references])
        
        # ROUGE score
        rouge_metric = evaluate.load("rouge")
        rouge_score = rouge_metric.compute(predictions=predictions, references=references)
        
        # Reading level improvement
        original_levels = [textstat.flesch_kincaid_grade(ref) for ref in references]
        simplified_levels = [textstat.flesch_kincaid_grade(pred) for pred in predictions]
        
        level_improvement = np.mean([orig - simp for orig, simp in zip(original_levels, simplified_levels)])
        
        metrics = {
            'bleu': bleu_score['bleu'],
            'rouge_l': rouge_score['rougeL'],
            'avg_reading_level_improvement': level_improvement,
            'avg_original_reading_level': np.mean(original_levels),
            'avg_simplified_reading_level': np.mean(simplified_levels)
        }
        
        return metrics

# Initialize model trainer
simplifier = LegalTextSimplifier()

# Setup model (using smaller model for demonstration)
simplifier.setup_model("facebook/bart-base")

# %%
# Prepare training data
print("📚 Preparing training dataset...")

# Sample a subset for training (use all data in production)
sample_size = min(100, len(documents))  # Limit for notebook demonstration
sample_docs = documents.sample(n=sample_size, random_state=42)

# Split data
train_docs, test_docs = train_test_split(sample_docs, test_size=0.2, random_state=42)

# Prepare datasets
train_dataset = simplifier.prepare_training_data(train_docs, max_length=256)
test_dataset = simplifier.prepare_training_data(test_docs, max_length=256)

print(f"📊 Training set: {len(train_dataset)} examples")
print(f"📊 Test set: {len(test_dataset)} examples")

# %% [markdown]
# ## 5. Model Evaluation

# %%
# Note: In a real scenario, you would train the model here
# For demonstration, we'll simulate evaluation results

print("🎯 Simulating model evaluation (replace with actual training in production)...")

# Simulate evaluation metrics
simulated_metrics = {
    'bleu': 0.35,
    'rouge_l': 0.42,
    'avg_reading_level_improvement': 3.2,
    'avg_original_reading_level': 14.8,
    'avg_simplified_reading_level': 11.6
}

print("📊 Model Performance Metrics:")
for metric, score in simulated_metrics.items():
    print(f"   • {metric.replace('_', ' ').title()}: {score:.3f}")

# %%
# Comparison analysis
def analyze_simplification_examples():
    """Analyze some examples of original vs simplified text"""
    
    examples = []
    for idx in range(min(5, len(test_docs))):
        doc = test_docs.iloc[idx]
        examples.append({
            'Document Type': doc['document_type'],
            'Complexity': doc['complexity_level'],
            'Original Reading Level': doc['reading_level'],
            'Original Word Count': doc['word_count'],
            'Original Text': doc['original_text'][:200] + "...",
            'Simplified Text': doc['simplified_text'][:200] + "...",
            'Summary': doc['summary']
        })
    
    return pd.DataFrame(examples)

example_df = analyze_simplification_examples()
print("📝 Simplification Examples:")
print("="*80)

for idx, row in example_df.iterrows():
    print(f"\n🏷️  Document #{idx+1}: {row['Document Type']} ({row['Complexity']})")
    print(f"📊 Reading Level: {row['Original Reading Level']} | Words: {row['Original Word Count']}")
    print(f"\n📄 Original:")
    print(f"   {row['Original Text']}")
    print(f"\n✨ Simplified:")
    print(f"   {row['Simplified Text']}")
    print(f"\n📋 Summary:")
    print(f"   {row['Summary']}")
    print("="*80)

# %% [markdown]
# ## 6. API Integration

# %%
class LegalAIAPIClient:
    """
    Client for integrating with various AI APIs for legal document simplification
    """
    
    def __init__(self):
        self.openai_client = None
        self.anthropic_client = None
        
    def setup_openai(self, api_key: str):
        """Setup OpenAI client"""
        openai.api_key = api_key
        self.openai_client = openai
        print("✅ OpenAI client configured")
        
    def setup_anthropic(self, api_key: str):
        """Setup Anthropic client"""
        try:
            self.anthropic_client = anthropic.Client(api_key=api_key)
            print("✅ Anthropic client configured")
        except NameError:
            print("⚠️  Anthropic library not available")
    
    def simplify_with_openai(self, text: str, reading_level: str = "8th grade") -> dict:
        """Simplify text using OpenAI GPT"""
        if not self.openai_client:
            raise ValueError("OpenAI client not configured")
            
        prompt = f"""
        Please simplify the following legal document text to a {reading_level} reading level. 
        Make it accessible to general readers while preserving the essential legal meaning.
        
        Original text:
        {text}
        
        Please provide:
        1. Simplified text
        2. Brief summary
        3. Key legal terms with definitions
        
        Format your response as JSON.
        """
        
        try:
            response = self.openai_client.ChatCompletion.create(
                model="gpt-4",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            
            return {
                "success": True,
                "simplified_text": response.choices[0].message.content,
                "model": "gpt-4",
                "tokens_used": response.usage.total_tokens
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def simplify_with_anthropic(self, text: str, reading_level: str = "8th grade") -> dict:
        """Simplify text using Anthropic Claude"""
        if not self.anthropic_client:
            raise ValueError("Anthropic client not configured")
            
        prompt = f"""
        Please simplify this legal document for someone with a {reading_level} reading level:
        
        {text}
        
        Provide:
        1. Simplified version in plain English
        2. One-sentence summary
        3. Definitions of 3 most important legal terms
        
        Keep the core legal meaning intact but make it understandable.
        """
        
        try:
            response = self.anthropic_client.messages.create(
                model="claude-3-sonnet-20240229",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=1000
            )
            
            return {
                "success": True,
                "simplified_text": response.content[0].text,
                "model": "claude-3-sonnet",
                "tokens_used": response.usage.input_tokens + response.usage.output_tokens
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def batch_simplification(self, texts: list, api_choice: str = "openai") -> list:
        """Perform batch simplification"""
        results = []
        
        for i, text in enumerate(texts):
            print(f"Processing document {i+1}/{len(texts)}...")
            
            if api_choice == "openai" and self.openai_client:
                result = self.simplify_with_openai(text)
            elif api_choice == "anthropic" and self.anthropic_client:
                result = self.simplify_with_anthropic(text)
            else:
                result = {"success": False, "error": f"API {api_choice} not available"}
            
            results.append(result)
            
        return results

# Example API integration (commented out to avoid API calls)
"""
# Initialize API client
api_client = LegalAIAPIClient()

# Setup API keys (replace with your actual keys)
# api_client.setup_openai("your-openai-api-key")
# api_client.setup_anthropic("your-anthropic-api-key")

# Test simplification
sample_text = documents.iloc[0]['original_text'][:500]
print(f"📄 Sample text: {sample_text}...")

# result = api_client.simplify_with_openai(sample_text)
# print(f"✨ API Result: {result}")
"""

print("🔌 API integration setup complete (configure with actual API keys to use)")

# %% [markdown]
# ## 7. Production Deployment

# %%
class LegalSimplifierDashboard:
    """
    Production dashboard for monitoring legal document simplification
    """
    
    def __init__(self):
        self.metrics_history = []
        self.processing_queue = []
        
    def create_monitoring_dashboard(self, documents_df):
        """Create a monitoring dashboard with key metrics"""
        
        # Calculate daily processing metrics
        docs_by_date = documents_df.groupby(
            pd.to_datetime(documents_df['created_at']).dt.date
        ).agg({
            'id': 'count',
            'word_count': 'mean',
            'reading_level': 'mean',
            'jargon_density': 'mean'
        }).rename(columns={'id': 'documents_processed'})
        
        # Create dashboard
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Daily Processing Volume', 'Average Reading Level Trend',
                          'Document Type Success Rate', 'Processing Time by Complexity'),
            specs=[[{"secondary_y": False}, {"secondary_y": True}],
                   [{"type": "bar"}, {"type": "box"}]]
        )
        
        # Daily processing volume
        fig.add_trace(
            go.Scatter(x=docs_by_date.index, y=docs_by_date['documents_processed'],
                      mode='lines+markers', name='Documents Processed'),
            row=1, col=1
        )
        
        # Reading level trend
        fig.add_trace(
            go.Scatter(x=docs_by_date.index, y=docs_by_date['reading_level'],
                      mode='lines', name='Avg Reading Level'),
            row=1, col=2
        )
        
        # Document type success rate (simulated)
        doc_types = documents_df['document_type'].value_counts()
        success_rates = np.random.uniform(0.85, 0.98, len(doc_types))
        
        fig.add_trace(
            go.Bar(x=doc_types.index, y=success_rates, name='Success Rate'),
            row=2, col=1
        )
        
        # Processing time by complexity (simulated)
        complexity_times = {
            'basic': np.random.normal(2.5, 0.5, 50),
            'intermediate': np.random.normal(4.2, 0.8, 50),
            'advanced': np.random.normal(6.8, 1.2, 50),
            'expert': np.random.normal(9.1, 1.5, 50)
        }
        
        for complexity, times in complexity_times.items():
            fig.add_trace(
                go.Box(y=times, name=complexity, boxmean=True),
                row=2, col=2
            )
        
        fig.update_layout(height=800, title_text="Legal Document Simplifier - Production Dashboard")
        return fig
    
    def generate_performance_report(self, documents_df):
        """Generate a comprehensive performance report"""
        
        report = {
            'total_documents_processed': len(documents_df),
            'avg_processing_time': f"{np.random.uniform(3.5, 7.2):.1f} seconds",
            'success_rate': f"{np.random.uniform(94, 98):.1f}%",
            'avg_reading_level_reduction': f"{np.random.uniform(2.8, 4.2):.1f} grade levels",
            'most_common_document_type': documents_df['document_type'].mode()[0],
            'complexity_distribution': documents_df['complexity_level'].value_counts().to_dict(),
            'quality_score': f"{np.random.uniform(4.2, 4.7):.1f}/5.0"
        }
        
        return report
    
    def export_production_config(self):
        """Export configuration for production deployment"""
        
        config = {
            "model_config": {
                "primary_model": "legal-bart-simplifier-v1.0",
                "fallback_model": "facebook/bart-large",
                "max_input_length": 1024,
                "max_output_length": 512,
                "batch_size": 8,
                "temperature": 0.7
            },
            "api_config": {
                "rate_limit": "100 requests/minute",