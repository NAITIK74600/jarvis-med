"""
Drug Database - Query drug information and interactions
"""

import requests
import json

class DrugDatabaseClient:
    """Interface to drug databases (PubChem, DrugBank, etc.)"""
    
    def __init__(self):
        """Initialize drug database client"""
        self.pubchem_base = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"
        self.cache = {}
    
    def check_interactions(self, drug_names):
        """
        Check drug-drug interactions
        
        Args:
            drug_names: String or list of drug names
        
        Returns:
            dict: Interaction information
        """
        if isinstance(drug_names, str):
            drugs = [d.strip() for d in drug_names.split(',')]
        else:
            drugs = drug_names
        
        # Demo interaction data
        interactions = {
            'drugs_analyzed': drugs,
            'interactions_found': 1 if len(drugs) > 1 else 0,
            'severity': 'Moderate' if len(drugs) > 1 else 'None',
            'description': self._generate_interaction_description(drugs),
            'recommendations': [
                'Monitor patient for side effects',
                'Consider dose adjustment',
                'Consult pharmacist if uncertain'
            ]
        }
        
        return interactions
    
    def _generate_interaction_description(self, drugs):
        """Generate interaction description"""
        if len(drugs) < 2:
            return 'No interactions - single drug analyzed'
        
        return f'Potential interaction between {drugs[0]} and {drugs[1]}. Monitor for increased adverse effects.'
    
    def get_drug_info(self, drug_name):
        """
        Get comprehensive drug information
        
        Args:
            drug_name: Drug name or identifier
        
        Returns:
            dict: Drug information
        """
        info = {
            'name': drug_name,
            'generic_name': drug_name.lower(),
            'brand_names': [drug_name, f'{drug_name} XR'],
            'drug_class': 'Example Drug Class',
            'mechanism': 'Inhibits specific enzyme pathway',
            'indications': [
                'Treatment of condition A',
                'Prevention of condition B'
            ],
            'dosage': {
                'adult': '10-20mg daily',
                'pediatric': 'Not recommended',
                'elderly': '5-10mg daily (reduced dose)'
            },
            'contraindications': [
                'Severe liver disease',
                'Known hypersensitivity'
            ],
            'side_effects': {
                'common': ['Nausea', 'Headache', 'Dizziness'],
                'serious': ['Liver toxicity', 'Allergic reaction']
            },
            'warnings': 'Monitor liver function during treatment'
        }
        
        return info
    
    def search_pubchem(self, compound_name):
        """
        Search PubChem for compound information
        
        Args:
            compound_name: Compound name
        
        Returns:
            dict: Compound data from PubChem
        """
        try:
            # Try to get actual PubChem data
            url = f"{self.pubchem_base}/compound/name/{compound_name}/JSON"
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                return {
                    'found': True,
                    'cid': data['PC_Compounds'][0]['id']['id']['cid'],
                    'name': compound_name,
                    'molecular_formula': self._extract_formula(data),
                    'molecular_weight': self._extract_weight(data),
                    'source': 'PubChem'
                }
        except:
            pass
        
        # Return demo data if API fails
        return {
            'found': False,
            'name': compound_name,
            'note': 'Using demo data - PubChem API unavailable',
            'molecular_formula': 'C8H9NO2',
            'molecular_weight': '151.16 g/mol'
        }
    
    def _extract_formula(self, pubchem_data):
        """Extract molecular formula from PubChem data"""
        try:
            props = pubchem_data['PC_Compounds'][0]['props']
            for prop in props:
                if prop['urn']['label'] == 'Molecular Formula':
                    return prop['value']['sval']
        except:
            pass
        return 'N/A'
    
    def _extract_weight(self, pubchem_data):
        """Extract molecular weight from PubChem data"""
        try:
            props = pubchem_data['PC_Compounds'][0]['props']
            for prop in props:
                if prop['urn']['label'] == 'Molecular Weight':
                    return f"{prop['value']['fval']} g/mol"
        except:
            pass
        return 'N/A'
    
    def calculate_dosage(self, drug, patient_weight, patient_age):
        """
        Calculate appropriate dosage
        
        Args:
            drug: Drug name
            patient_weight: Patient weight in kg
            patient_age: Patient age in years
        
        Returns:
            dict: Dosage recommendation
        """
        # Simple demo calculation
        base_dose = 10  # mg/kg
        
        if patient_age < 18:
            dose_mg_kg = base_dose * 0.8
        elif patient_age > 65:
            dose_mg_kg = base_dose * 0.6
        else:
            dose_mg_kg = base_dose
        
        total_dose = dose_mg_kg * patient_weight
        
        return {
            'drug': drug,
            'patient_weight': f'{patient_weight} kg',
            'patient_age': f'{patient_age} years',
            'recommended_dose': f'{total_dose:.1f} mg/day',
            'dosing_frequency': 'Once daily',
            'notes': 'This is a simplified calculation. Consult prescribing information.'
        }
    
    def find_alternatives(self, drug_name):
        """
        Find alternative medications
        
        Args:
            drug_name: Current drug name
        
        Returns:
            list: Alternative medications
        """
        alternatives = [
            {
                'name': f'Alternative A to {drug_name}',
                'class': 'Same class',
                'benefits': 'Similar efficacy, better tolerance'
            },
            {
                'name': f'Alternative B to {drug_name}',
                'class': 'Different class',
                'benefits': 'Different mechanism, fewer interactions'
            }
        ]
        
        return alternatives
