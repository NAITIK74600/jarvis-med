"""
Medical AI Engine - Google Gemini Pro for Medical Research
"""

import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

class MedicalAIEngine:
    """AI Engine specialized for medical research"""
    
    def __init__(self):
        """Initialize medical AI with Google Gemini"""
        self.api_key = os.getenv('GOOGLE_API_KEY')
        self.demo_mode = False
        
        if not self.api_key:
            print("Warning: GOOGLE_API_KEY not found. Running in DEMO MODE (Mock AI).")
            self.demo_mode = True
            self.llm = None
        else:
            # Initialize Gemini Pro (Using Flash model for better quota handling)
            self.llm = ChatGoogleGenerativeAI(
                model="gemini-flash-latest",
                google_api_key=self.api_key,
                temperature=0.3,  # Lower temperature for medical accuracy
                convert_system_message_to_human=True
            )
        
        # Medical research system prompt
        self.system_prompt = """You are JARVIS-MED, an AI medical research assistant specialized in:
- Clinical trial data analysis
- Drug discovery and pharmaceutical research
- Medical literature review and summarization
- Biostatistics and epidemiology
- Molecular biology and chemistry
- Regulatory compliance (FDA, HIPAA)

Provide accurate, evidence-based responses for medical research tasks.
Always cite sources when referencing medical information.
Prioritize patient safety and data privacy in all recommendations.
"""
    
    def query(self, user_message, context=None):
        """
        Query the medical AI
        
        Args:
            user_message: User's question or command
            context: Additional context (e.g., data, previous results)
        
        Returns:
            str: AI response
        """
        if self.demo_mode:
            return "DEMO MODE: AI simulation requires GOOGLE_API_KEY. (Simulated Response: The interaction appears safe based on standard protocols, but genetic factors should be verified.)"

        # Build prompt
        if context:
            full_prompt = f"{self.system_prompt}\n\nContext: {context}\n\nUser: {user_message}"
        else:
            full_prompt = f"{self.system_prompt}\n\nUser: {user_message}"
        
        # Get response
        try:
            response = self.llm.invoke(full_prompt)
            return response.content
        except Exception as e:
            return f"Error querying AI: {str(e)}"
    
    def generate_code(self, task_description, language="python"):
        """
        Generate medical research code
        
        Args:
            task_description: What code to generate
            language: Programming language (default: python)
        
        Returns:
            str: Generated code
        """
        prompt = f"""{self.system_prompt}

Generate {language} code for the following medical research task:
{task_description}

Requirements:
- Use appropriate medical/scientific libraries (pandas, scipy, biopython, rdkit, etc.)
- Include error handling
- Add comments explaining medical/statistical concepts
- Follow best practices for reproducible research
- Include example usage

Provide only the code with comments, no additional explanation.
"""
        
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"# Error generating code: {str(e)}"
    
    def analyze_medical_data(self, data_description, analysis_type):
        """
        Provide guidance for medical data analysis
        
        Args:
            data_description: Description of the dataset
            analysis_type: Type of analysis (e.g., "survival", "efficacy", "safety")
        
        Returns:
            str: Analysis recommendations
        """
        prompt = f"""{self.system_prompt}

Dataset: {data_description}
Analysis Type: {analysis_type}

Provide a detailed analysis plan including:
1. Appropriate statistical tests
2. Data preprocessing steps
3. Visualization recommendations
4. Interpretation guidelines
5. Potential confounders to consider
"""
        
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"Error: {str(e)}"
    
    def summarize_literature(self, topic, papers_text=None):
        """
        Summarize medical literature on a topic
        
        Args:
            topic: Research topic
            papers_text: Text from papers (optional)
        
        Returns:
            str: Literature summary
        """
        if papers_text:
            prompt = f"""{self.system_prompt}

Summarize the following medical research papers on {topic}:

{papers_text}

Provide:
1. Key findings
2. Methodologies used
3. Clinical implications
4. Research gaps
5. Future directions
"""
        else:
            prompt = f"""{self.system_prompt}

Provide a comprehensive overview of current research on: {topic}

Include:
1. Current state of knowledge
2. Major recent findings
3. Ongoing controversies
4. Clinical applications
5. Future research directions
"""
        
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"Error: {str(e)}"
    
    def check_drug_interactions(self, drugs_list):
        """
        Analyze potential drug interactions (informational only)
        
        Args:
            drugs_list: List of drug names
        
        Returns:
            str: Interaction analysis
        """
        drugs = ", ".join(drugs_list)
        
        prompt = f"""{self.system_prompt}

Analyze potential drug-drug interactions for: {drugs}

Note: This is for research purposes only, not clinical advice.

Provide:
1. Known major interactions
2. Mechanism of interaction
3. Clinical significance
4. Monitoring recommendations
5. References to interaction databases

Disclaimer: This is informational only. Always consult drug interaction databases and clinical guidelines.
"""
        
        try:
            response = self.llm.invoke(prompt)
            return response.content
        except Exception as e:
            return f"Error: {str(e)}"
