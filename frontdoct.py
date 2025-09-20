#!/usr/bin/env python3
"""
Legal Document Dataset Generator and Manager
Creates synthetic legal document datasets for training AI simplification models
"""

import json
import csv
import random
import string
import uuid
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import sqlite3
import pandas as pd
from pathlib import Path
import re

class LegalDatasetGenerator:
    """
    Generates synthetic legal document datasets for AI training and testing
    """
    
    def __init__(self, output_dir: str = "datasets"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize database
        self.db_path = self.output_dir / "legal_documents.db"
        self.init_database()
        
        # Legal document templates
        self.contract_types = [
            "rental_agreement", "employment_contract", "service_agreement",
            "non_disclosure_agreement", "purchase_agreement", "licensing_agreement",
            "partnership_agreement", "loan_agreement", "consulting_agreement",
            "software_license", "terms_of_service", "privacy_policy"
        ]
        
        # Legal complexity levels
        self.complexity_levels = {
            "basic": {"reading_level": 6, "jargon_density": 0.1},
            "intermediate": {"reading_level": 8, "jargon_density": 0.3},
            "advanced": {"reading_level": 12, "jargon_density": 0.5},
            "expert": {"reading_level": 16, "jargon_density": 0.7}
        }
        
        # Legal terms dictionary
        self.legal_terms = {
            "whereas": "considering that",
            "heretofore": "before this time",
            "hereinafter": "from now on",
            "party of the first part": "first party",
            "party of the second part": "second party",
            "lessor": "landlord",
            "lessee": "tenant",
            "assignor": "person giving rights",
            "assignee": "person receiving rights",
            "grantor": "person giving property",
            "grantee": "person receiving property",
            "indemnify": "protect from legal responsibility",
            "covenant": "promise",
            "consideration": "payment or benefit",
            "pursuant to": "according to",
            "notwithstanding": "despite",
            "severability": "if one part is invalid, others remain valid",
            "force majeure": "unforeseeable circumstances",
            "liquidated damages": "predetermined compensation amount",
            "arbitration": "dispute resolution outside court",
            "mediation": "assisted negotiation to resolve disputes"
        }

    def init_database(self):
        """Initialize SQLite database for storing datasets"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id TEXT PRIMARY KEY,
            document_type TEXT NOT NULL,
            complexity_level TEXT NOT NULL,
            original_text TEXT NOT NULL,
            simplified_text TEXT NOT NULL,
            summary TEXT,
            reading_level INTEGER,
            word_count INTEGER,
            jargon_density REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            metadata TEXT
        )
        ''')
        
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS term_definitions (
            id TEXT PRIMARY KEY,
            term TEXT NOT NULL,
            definition TEXT NOT NULL,
            category TEXT,
            difficulty_level TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS training_pairs (
            id TEXT PRIMARY KEY,
            document_id TEXT,
            original_sentence TEXT NOT NULL,
            simplified_sentence TEXT NOT NULL,
            simplification_type TEXT,
            confidence_score REAL,
            FOREIGN KEY (document_id) REFERENCES documents (id)
        )
        ''')
        
        conn.commit()
        conn.close()

    def generate_rental_agreement(self, complexity: str = "intermediate") -> Tuple[str, str, str]:
        """Generate rental agreement with original and simplified versions"""
        
        # Names and places
        landlord_name = self.generate_name()
        tenant_name = self.generate_name()
        property_address = self.generate_address()
        rent_amount = random.randint(800, 3000)
        
        if complexity == "advanced":
            original = f"""
RESIDENTIAL LEASE AGREEMENT

WHEREAS, {landlord_name} (hereinafter referred to as "Lessor") is the lawful owner of certain real property located at {property_address} (hereinafter referred to as "Premises");

WHEREAS, {tenant_name} (hereinafter referred to as "Lessee") desires to lease said Premises from Lessor;

NOW, THEREFORE, in consideration of the mutual covenants and agreements hereinafter set forth and for other good and valuable consideration, the receipt and sufficiency of which are hereby acknowledged, the parties agree as follows:

1. DEMISE AND TERM: Lessor hereby demises and lets unto Lessee, and Lessee hereby takes and hires from Lessor, the Premises for a term commencing on the first day of the next calendar month and continuing for a period of twelve (12) months, unless sooner terminated pursuant to the provisions hereof.

2. RENT: Lessee covenants and agrees to pay to Lessor as rent for said Premises the sum of ${rent_amount:,} per month, payable in advance on the first day of each month during the term hereof, without demand, deduction, or set-off.

3. SECURITY DEPOSIT: Upon execution hereof, Lessee shall deposit with Lessor the sum of ${rent_amount * 2:,} as security for the faithful performance by Lessee of all terms, covenants, and conditions of this Lease Agreement.

4. USE OF PREMISES: The Premises shall be used and occupied by Lessee exclusively as a private dwelling and for no other purpose whatsoever without the prior written consent of Lessor.

5. INDEMNIFICATION: Lessee shall indemnify and hold harmless Lessor from and against any and all claims, damages, costs, and expenses arising from Lessee's use and occupancy of the Premises.
"""
            
            simplified = f"""
RENTAL AGREEMENT

This agreement is between {landlord_name} (the landlord) and {tenant_name} (the tenant) for the property at {property_address}.

BASIC TERMS:
• The tenant will rent this property for 12 months starting next month
• Monthly rent: ${rent_amount:,} (due on the 1st of each month)
• Security deposit: ${rent_amount * 2:,} (refundable when you move out if property is undamaged)

IMPORTANT RULES:
1. This property can only be used as a home - no business activities
2. Rent must be paid on time each month
3. The tenant is responsible for any damage they cause
4. The security deposit protects the landlord if the tenant breaks the rules or damages the property

Both parties agree to follow all the terms in this agreement.
"""
            
            summary = f"This is a 12-month rental agreement between {landlord_name} (landlord) and {tenant_name} (tenant) for ${rent_amount:,}/month rent plus ${rent_amount * 2:,} security deposit."
            
        else:  # intermediate complexity
            original = f"""
RENTAL AGREEMENT

This lease agreement is made between {landlord_name} (Landlord) and {tenant_name} (Tenant) for the property located at {property_address}.

TERMS:
1. Lease Period: 12 months beginning next month
2. Monthly Rent: ${rent_amount:,} due on the 1st of each month
3. Security Deposit: ${rent_amount * 2:,} required upon signing
4. Property Use: Residential only - no commercial activities
5. Tenant Responsibilities: Keep property clean and report any damage immediately
6. Landlord Responsibilities: Maintain property in habitable condition

Both parties agree to these terms and conditions.
"""
            
            simplified = f"""
RENTAL AGREEMENT - SIMPLE VERSION

Landlord: {landlord_name}
Tenant: {tenant_name}
Property: {property_address}

KEY DETAILS:
• You're renting this place for 1 year starting next month
• Monthly rent: ${rent_amount:,} (pay by the 1st each month)
• Security deposit: ${rent_amount * 2:,} (you'll get this back if you don't damage anything)
• This is for living only - you can't run a business here
• Keep the place clean and tell the landlord if anything breaks
• The landlord will keep the property in good condition

Both people agree to follow these rules.
"""
            
            summary = f"A simple 1-year rental agreement for ${rent_amount:,}/month with a ${rent_amount * 2:,} security deposit."
            
        return original, simplified, summary

    def generate_employment_contract(self, complexity: str = "intermediate") -> Tuple[str, str, str]:
        """Generate employment contract with variations"""
        
        company_name = self.generate_company_name()
        employee_name = self.generate_name()
        position = self.generate_job_title()
        salary = random.randint(40000, 120000)
        
        if complexity == "advanced":
            original = f"""
EMPLOYMENT AGREEMENT

This Employment Agreement ("Agreement") is entered into as of the date last signed below ("Effective Date") between {company_name}, a corporation organized under the laws of Delaware ("Company"), and {employee_name} ("Employee").

WHEREAS, Company desires to employ Employee, and Employee desires to be employed by Company, subject to the terms and conditions set forth herein;

NOW, THEREFORE, in consideration of the mutual covenants and agreements contained herein and for other good and valuable consideration, the receipt and sufficiency of which are hereby acknowledged, the parties agree as follows:

1. EMPLOYMENT: Company hereby employs Employee, and Employee hereby accepts employment with Company, as {position}, subject to the terms and conditions of this Agreement.

2. COMPENSATION: As compensation for services hereunder, Company shall pay Employee an annual base salary of ${salary:,}, payable in accordance with Company's standard payroll practices, subject to applicable tax withholdings and other authorized deductions.

3. CONFIDENTIALITY: Employee acknowledges that during the course of employment, Employee may have access to confidential and proprietary information of Company. Employee covenants not to disclose such information to any third party without Company's prior written consent.

4. TERMINATION: This Agreement may be terminated by either party with or without cause upon thirty (30) days' written notice to the other party.
"""
            
            simplified = f"""
JOB AGREEMENT

This is a work agreement between {company_name} (the company) and {employee_name} (the employee).

JOB DETAILS:
• Position: {position}
• Salary: ${salary:,} per year
• Payment: Regular paychecks (taxes will be taken out)

IMPORTANT RULES:
1. You agree to work for this company in the {position} role
2. The company will pay you ${salary:,} per year in regular paychecks
3. You cannot share company secrets with anyone outside the company
4. Either you or the company can end this job with 30 days notice

Both sides agree to these terms.
"""
            
            summary = f"Employment agreement for {employee_name} as {position} at {company_name} for ${salary:,} annually with 30-day termination notice."
            
        else:  # intermediate
            original = f"""
EMPLOYMENT CONTRACT

Employee: {employee_name}
Company: {company_name}
Position: {position}
Start Date: Next Monday

TERMS OF EMPLOYMENT:
1. Annual Salary: ${salary:,}
2. Work Schedule: Full-time, 40 hours per week
3. Benefits: Health insurance, vacation time as per company policy
4. Confidentiality: Employee must not share company information with outsiders
5. Termination: Either party can end employment with 2 weeks notice

By signing below, both parties agree to these terms.
"""
            
            simplified = f"""
JOB CONTRACT - EASY TO UNDERSTAND

Who: {employee_name} will work for {company_name}
Job: {position}
Pay: ${salary:,} per year
Schedule: 40 hours per week, full-time

WHAT YOU GET:
• Regular salary payments
• Health insurance
• Vacation time

WHAT YOU MUST DO:
• Work full-time hours
• Don't share company secrets
• Give 2 weeks notice if you want to quit

The company can also end your job with 2 weeks notice.
"""
            
            summary = f"Full-time employment contract for {position} role at ${salary:,} annually with standard benefits."
            
        return original, simplified, summary

    def generate_nda(self, complexity: str = "intermediate") -> Tuple[str, str, str]:
        """Generate Non-Disclosure Agreement"""
        
        company_name = self.generate_company_name()
        recipient_name = self.generate_name()
        
        if complexity == "advanced":
            original = f"""
MUTUAL NON-DISCLOSURE AGREEMENT

This Mutual Non-Disclosure Agreement ("Agreement") is entered into on the date last signed below ("Effective Date") by and between {company_name}, a Delaware corporation ("Company"), and {recipient_name} ("Recipient").

RECITALS

WHEREAS, the parties wish to explore potential business opportunities that may be of mutual benefit and in connection with such discussions, each party may disclose to the other certain confidential and proprietary information;

WHEREAS, each party wishes to ensure that any confidential information disclosed by one party to the other will be maintained in confidence;

NOW, THEREFORE, in consideration of the mutual covenants and agreements set forth herein, the parties agree as follows:

1. CONFIDENTIAL INFORMATION: For purposes of this Agreement, "Confidential Information" shall mean any and all non-public, proprietary, or confidential information, in any form or medium, disclosed by one party to the other, including but not limited to technical data, trade secrets, know-how, research, product plans, customers, customer lists, markets, software, developments, inventions, processes, formulas, technology, designs, drawings, engineering, hardware configuration information, marketing, finances, or other business information.

2. NON-DISCLOSURE: Each party agrees not to disclose any Confidential Information received from the other party to any third parties and to use such Confidential Information solely for the purpose of evaluating potential business opportunities.

3. TERM: This Agreement shall remain in effect for a period of five (5) years from the Effective Date, unless terminated earlier by mutual written consent of the parties.
"""
            
            simplified = f"""
PRIVACY AGREEMENT (NDA)

This agreement is between {company_name} and {recipient_name} to protect private business information.

WHAT THIS MEANS:
Both parties want to discuss potential business opportunities, but they need to share private information to do this. This agreement protects that private information.

RULES:
1. "Private information" means any business secrets, customer lists, financial data, product plans, or other confidential business information
2. You cannot share this private information with anyone else
3. You can only use this information to evaluate possible business deals
4. This agreement lasts for 5 years

CONSEQUENCES:
If you break these rules and share private information, you could face legal action and have to pay damages.

Both parties agree to keep each other's business information private.
"""
            
            summary = f"5-year mutual non-disclosure agreement between {company_name} and {recipient_name} to protect confidential business information during potential partnership discussions."
            
        return original, simplified, summary

    def generate_name(self) -> str:
        """Generate random person name"""
        first_names = ["John", "Jane", "Michael", "Sarah", "David", "Lisa", "Robert", "Mary", 
                      "William", "Jennifer", "James", "Patricia", "Richard", "Linda"]
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", 
                     "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez"]
        return f"{random.choice(first_names)} {random.choice(last_names)}"

    def generate_company_name(self) -> str:
        """Generate random company name"""
        prefixes = ["Tech", "Global", "Advanced", "Premier", "Dynamic", "Innovative", "Strategic"]
        suffixes = ["Solutions", "Systems", "Corp", "Inc", "Technologies", "Enterprises", "Group"]
        return f"{random.choice(prefixes)} {random.choice(suffixes)}"

    def generate_job_title(self) -> str:
        """Generate random job title"""
        titles = ["Software Engineer", "Marketing Manager", "Sales Representative", "Data Analyst",
                 "Project Manager", "Business Analyst", "Customer Service Rep", "Accountant",
                 "HR Specialist", "Operations Manager", "Developer", "Designer"]
        return random.choice(titles)

    def generate_address(self) -> str:
        """Generate random address"""
        streets = ["Main St", "Oak Ave", "Park Rd", "First St", "Second St", "Elm St", "Maple Ave"]
        return f"{random.randint(100, 9999)} {random.choice(streets)}, City, ST {random.randint(10000, 99999)}"

    def calculate_reading_level(self, text: str) -> int:
        """Calculate approximate reading level using Flesch-Kincaid formula (simplified)"""
        sentences = len(re.split(r'[.!?]+', text))
        words = len(text.split())
        syllables = sum([self.count_syllables(word) for word in text.split()])
        
        if sentences == 0 or words == 0:
            return 1
        
        # Simplified Flesch-Kincaid Grade Level
        grade_level = 0.39 * (words / sentences) + 11.8 * (syllables / words) - 15.59
        return max(1, int(grade_level))

    def count_syllables(self, word: str) -> int:
        """Count syllables in a word (simplified method)"""
        word = word.lower().strip()
        vowels = 'aeiouy'
        count = 0
        prev_char_was_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not prev_char_was_vowel:
                count += 1
            prev_char_was_vowel = is_vowel
        
        # Adjust for silent 'e'
        if word.endswith('e') and count > 1:
            count -= 1
            
        return max(1, count)

    def calculate_jargon_density(self, text: str) -> float:
        """Calculate the density of legal jargon in text"""
        words = text.lower().split()
        legal_word_count = sum(1 for word in words if any(term in word for term in self.legal_terms.keys()))
        return legal_word_count / len(words) if words else 0.0

    def generate_dataset(self, num_documents: int = 1000, complexity_distribution: Dict[str, float] = None):
        """Generate a complete dataset of legal documents"""
        
        if complexity_distribution is None:
            complexity_distribution = {
                "basic": 0.2,
                "intermediate": 0.4,
                "advanced": 0.3,
                "expert": 0.1
            }
        
        documents = []
        
        for i in range(num_documents):
            # Select document type and complexity
            doc_type = random.choice(self.contract_types)
            complexity = random.choices(
                list(complexity_distribution.keys()),
                weights=list(complexity_distribution.values())
            )[0]
            
            # Generate document based on type
            if doc_type == "rental_agreement":
                original, simplified, summary = self.generate_rental_agreement(complexity)
            elif doc_type == "employment_contract":
                original, simplified, summary = self.generate_employment_contract(complexity)
            elif doc_type == "non_disclosure_agreement":
                original, simplified, summary = self.generate_nda(complexity)
            else:
                # Default to rental agreement for other types
                original, simplified, summary = self.generate_rental_agreement(complexity)
            
            # Calculate metrics
            reading_level = self.calculate_reading_level(original)
            word_count = len(original.split())
            jargon_density = self.calculate_jargon_density(original)
            
            document = {
                "id": str(uuid.uuid4()),
                "document_type": doc_type,
                "complexity_level": complexity,
                "original_text": original.strip(),
                "simplified_text": simplified.strip(),
                "summary": summary.strip(),
                "reading_level": reading_level,
                "word_count": word_count,
                "jargon_density": jargon_density,
                "created_at": datetime.now().isoformat(),
                "metadata": json.dumps({
                    "generated_by": "LegalDatasetGenerator",
                    "version": "1.0"
                })
            }
            
            documents.append(document)
            
            if (i + 1) % 100 == 0:
                print(f"Generated {i + 1} documents...")
        
        return documents

    def save_to_database(self, documents: List[Dict]):
        """Save documents to SQLite database"""
        conn = sqlite3.connect(self.db_path)
        
        for doc in documents:
            conn.execute('''
            INSERT OR REPLACE INTO documents 
            (id, document_type, complexity_level, original_text, simplified_text, 
             summary, reading_level, word_count, jargon_density, created_at, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                doc["id"], doc["document_type"], doc["complexity_level"],
                doc["original_text"], doc["simplified_text"], doc["summary"],
                doc["reading_level"], doc["word_count"], doc["jargon_density"],
                doc["created_at"], doc["metadata"]
            ))
        
        conn.commit()
        conn.close()
        print(f"Saved {len(documents)} documents to database")

    def export_to_csv(self, documents: List[Dict], filename: str = "legal_documents.csv"):
        """Export documents to CSV file"""
        filepath = self.output_dir / filename
        
        df = pd.DataFrame(documents)
        df.to_csv(filepath, index=False)
        print(f"Exported {len(documents)} documents to {filepath}")

    def export_to_json(self, documents: List[Dict], filename: str = "legal_documents.json"):
        """Export documents to JSON file"""
        filepath = self.output_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(documents, f, indent=2)
        print(f"Exported {len(documents)} documents to {filepath}")

    def create_training_pairs(self, documents: List[Dict]) -> List[Dict]:
        """Create sentence-level training pairs from documents"""
        training_pairs = []
        
        for doc in documents:
            original_sentences = re.split(r'[.!?]+', doc["original_text"])
            simplified_sentences = re.split(r'[.!?]+', doc["simplified_text"])
            
            # Match sentences (simplified approach)
            for i, orig_sent in enumerate(original_sentences):
                if i < len(simplified_sentences) and orig_sent.strip():
                    pair = {
                        "id": str(uuid.uuid4()),
                        "document_id": doc["id"],
                        "original_sentence": orig_sent.strip(),
                        "simplified_sentence": simplified_sentences[i].strip(),
                        "simplification_type": "sentence_level",
                        "confidence_score": random.uniform(0.7, 0.95)
                    }
                    training_pairs.append(pair)
        
        return training_pairs

    def generate_term_definitions(self) -> List[Dict]:
        """Generate legal term definitions dataset"""
        terms = []
        
        for term, definition in self.legal_terms.items():
            term_data = {
                "id": str(uuid.uuid4()),
                "term": term,
                "definition": definition,
                "category": "legal_jargon",
                "difficulty_level": random.choice(["basic", "intermediate", "advanced"]),
                "created_at": datetime.now().isoformat()
            }
            terms.append(term_data)
        
        return terms

    def create_complete_dataset(self, num_documents: int = 1000):
        """Create a complete dataset with all components"""
        print("🚀 Starting Legal Document Dataset Generation...")
        
        # Generate main documents
        print("📄 Generating legal documents...")
        documents = self.generate_dataset(num_documents)
        
        # Generate training pairs
        print("🔗 Creating training pairs...")
        training_pairs = self.create_training_pairs(documents)
        
        # Generate term definitions
        print("📚 Generating term definitions...")
        terms = self.generate_term_definitions()
        
        # Save to database
        print("💾 Saving to database...")
        self.save_to_database(documents)
        
        # Save training pairs to database
        conn = sqlite3.connect(self.db_path)
        for pair in training_pairs:
            conn.execute('''
            INSERT OR REPLACE INTO training_pairs 
            (id, document_id, original_sentence, simplified_sentence, 
             simplification_type, confidence_score)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                pair["id"], pair["document_id"], pair["original_sentence"],
                pair["simplified_sentence"], pair["simplification_type"],
                pair["confidence_score"]
            ))
        
        # Save term definitions
        for term in terms:
            conn.execute('''
            INSERT OR REPLACE INTO term_definitions 
            (id, term, definition, category, difficulty_level, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                term["id"], term["term"], term["definition"],
                term["category"], term["difficulty_level"], term["created_at"]
            ))
        
        conn.commit()
        conn.close()
        
        # Export files
        print("📁 Exporting files...")
        self.export_to_csv(documents)
        self.export_to_json(documents)
        
        # Create summary report
        self.create_dataset_report(documents, training_pairs, terms)
        
        print("✅ Dataset generation complete!")
        print(f"📊 Generated:")
        print(f"   • {len(documents)} legal documents")
        print(f"   • {len(training_pairs)} training pairs")
        print(f"   • {len(terms)} term definitions")
        print(f"📁 Files saved to: {self.output_dir}")

    def create_dataset_report(self, documents: List[Dict], training_pairs: List[Dict], terms: List[Dict]):
        """Create a summary report of the generated dataset"""
        report_path = self.output_dir / "dataset_report.md"
        
        # Calculate statistics
        doc_types = {}
        complexity_levels = {}
        avg_word_count = sum(doc["word_count"] for doc in documents) / len(documents)
        avg_reading_level = sum(doc["reading_level"] for doc in documents) / len(documents)
        avg_jargon_density = sum(doc["jargon_density"] for doc in documents) / len(documents)
        
        for doc in documents:
            doc_types[doc["document_type"]] = doc_types.get(doc["document_type"], 0) + 1
            complexity_levels[doc["complexity_level"]] = complexity_levels.get(doc["complexity_level"], 0) + 1
        
        report = f"""# Legal Document Dataset Report

Generated on: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Dataset Overview

- **Total Documents**: {len(documents):,}
- **Training Pairs**: {len(training_pairs):,}
- **Term Definitions**: {len(terms):,}

## Document Statistics

### Document Types
{chr(10).join(f"- {doc_type}: {count:,} ({count/len(documents)*100:.1f}%)" for doc_type, count in doc_types.items())}

### Complexity Levels
{chr(10).join(f"- {level}: {count:,} ({count/len(documents)*100:.1f}%)" for level, count in complexity_levels.items())}

### Content Metrics
- **Average Word Count**: {avg_word_count:.0f} words
- **Average Reading Level**: {avg_reading_level:.1f} grade level
- **Average Jargon Density**: {avg_jargon_density:.1%}

## File Structure

```
{self.output_dir}/
├── legal_documents.db          # SQLite database with all data
├── legal_documents.csv         # CSV export of documents
├── legal_documents.json        # JSON export of documents
└── dataset_report.md          # This report
```

## Usage

### Loading the Dataset

```python
import sqlite3
import pandas as pd

# Load from database
conn = sqlite3.connect('legal_documents.db')
documents = pd.read_sql_query("SELECT * FROM documents", conn)
training_pairs = pd.read_sql_query("SELECT * FROM training_pairs", conn)
terms = pd.read_sql_query("SELECT * FROM term_definitions", conn)

# Load from CSV
documents = pd.read_csv('legal_documents.csv')
```

### Training Models

This dataset can be used for:
- **Text Simplification**: Use original_text → simplified_text pairs
- **Legal Term Definition**: Use term_definitions table
- **Document Classification**: Use document_type labels
- **Reading Level Prediction**: Use reading_level targets
- **Jargon Detection**: Use jargon_density metrics

## Data Quality Notes

- All documents are synthetically generated for training purposes
- Legal accuracy is not guaranteed - for educational use only
- Sentence-level alignments are approximate
- Term definitions are simplified for accessibility

## Legal Disclaimer

This dataset is for educational and research purposes only. The generated legal documents are synthetic and should not be used for actual legal purposes. Always consult qualified legal professionals for real legal matters.
"""
        
        with open(report_path, 'w') as f:
            f.write(report)
        
        print(f"📊 Dataset report saved to: {report_path}")


def main():
    """Main function to generate the dataset"""
    generator = LegalDatasetGenerator()
    
    # Generate a complete dataset
    generator.create_complete_dataset(num_documents=1000)


if __name__ == "__main__":
    main()