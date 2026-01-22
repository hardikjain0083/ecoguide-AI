"""
EcoGuide AI - Municipal Waste Management Assistant
Helps users bridge the gap between sustainability policies and daily waste-sorting actions.
Supports SDG 12: Responsible Consumption and Production
"""

import json
import re
from typing import Dict, List, Optional, Tuple
from enum import Enum
from pathlib import Path


class WasteCategory(Enum):
    """Waste classification categories"""
    ORGANIC = "Organic"
    RECYCLABLE = "Recyclable"
    HAZARDOUS = "Hazardous"
    GENERAL_LANDFILL = "General Landfill"


class EcoGuideAI:
    """
    Intelligent assistant specialized in municipal waste management and circular economy.
    """
    
    def __init__(self, policy_db_path: str = "local_waste_policy_db.json"):
        """
        Initialize EcoGuide AI with local waste policy database.
        
        Args:
            policy_db_path: Path to the local waste policy database JSON file
        """
        self.policy_db_path = policy_db_path
        self.policy_db = self._load_policy_database()
        self.hazardous_keywords = [
            'battery', 'chemical', 'paint', 'solvent', 'pesticide', 
            'medicine', 'medical', 'syringe', 'needle', 'thermometer',
            'mercury', 'asbestos', 'oil', 'gasoline', 'propane', 
            'aerosol', 'bleach', 'ammonia', 'acid', 'toxic'
        ]
        self.organic_keywords = [
            'food', 'fruit', 'vegetable', 'meat', 'fish', 'dairy',
            'bread', 'coffee', 'tea', 'eggshell', 'peel', 'compost',
            'organic', 'biodegradable', 'plant', 'garden', 'yard waste'
        ]
        self.recyclable_keywords = [
            'paper', 'cardboard', 'plastic', 'bottle', 'can', 'metal',
            'aluminum', 'glass', 'jar', 'container', 'newspaper', 'magazine',
            'envelope', 'box', 'tin', 'steel'
        ]
    
    def _load_policy_database(self) -> Dict:
        """Load local waste policy database from JSON file."""
        try:
            if Path(self.policy_db_path).exists():
                with open(self.policy_db_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            else:
                # Return default empty structure
                return {
                    "municipality": "Default",
                    "policies": {},
                    "special_rules": []
                }
        except Exception as e:
            print(f"Warning: Could not load policy database: {e}")
            return {
                "municipality": "Default",
                "policies": {},
                "special_rules": []
            }
    
    def _search_policy_database(self, item_description: str) -> Optional[Dict]:
        """
        Search local waste policy database for specific item rules (RAG simulation).
        
        Args:
            item_description: Description of the item to search for
            
        Returns:
            Policy information if found, None otherwise
        """
        item_lower = item_description.lower()
        
        # Search in policies
        for item_name, policy_info in self.policy_db.get("policies", {}).items():
            if item_name.lower() in item_lower or item_lower in item_name.lower():
                return policy_info
        
        # Search in special rules
        for rule in self.policy_db.get("special_rules", []):
            keywords = rule.get("keywords", [])
            if any(keyword.lower() in item_lower for keyword in keywords):
                return rule
        
        return None
    
    def classify_item(self, item_description: str, item_image_path: Optional[str] = None) -> Tuple[WasteCategory, float, Optional[Dict]]:
        """
        Classify an item into waste categories.
        
        Args:
            item_description: Text description of the item
            item_image_path: Optional path to item image (for future image processing)
            
        Returns:
            Tuple of (category, confidence, local_policy_info)
        """
        item_lower = item_description.lower()
        
        # First, check local policy database (RAG - prioritize local rules)
        local_policy = self._search_policy_database(item_description)
        if local_policy and "category" in local_policy:
            category_str = local_policy["category"]
            try:
                category = WasteCategory[category_str.upper().replace(" ", "_")]
                return category, 0.9, local_policy
            except KeyError:
                pass
        
        # Classification logic based on keywords and patterns
        hazardous_score = sum(1 for keyword in self.hazardous_keywords if keyword in item_lower)
        organic_score = sum(1 for keyword in self.organic_keywords if keyword in item_lower)
        recyclable_score = sum(1 for keyword in self.recyclable_keywords if keyword in item_lower)
        
        # Special patterns
        if any(word in item_lower for word in ['battery', 'lithium', 'lead-acid']):
            return WasteCategory.HAZARDOUS, 0.95, local_policy
        if any(word in item_lower for word in ['food', 'organic waste', 'compost']):
            return WasteCategory.ORGANIC, 0.9, local_policy
        if any(word in item_lower for word in ['plastic bottle', 'aluminum can', 'glass jar']):
            return WasteCategory.RECYCLABLE, 0.9, local_policy
        
        # Determine category based on scores
        scores = {
            WasteCategory.HAZARDOUS: hazardous_score,
            WasteCategory.ORGANIC: organic_score,
            WasteCategory.RECYCLABLE: recyclable_score,
            WasteCategory.GENERAL_LANDFILL: 0
        }
        
        max_score = max(scores.values())
        if max_score == 0:
            category = WasteCategory.GENERAL_LANDFILL
            confidence = 0.6
        else:
            category = max(scores, key=scores.get)
            confidence = min(0.6 + (max_score * 0.1), 0.95)
        
        return category, confidence, local_policy
    
    def get_circular_economy_tip(self, item_description: str, category: WasteCategory) -> str:
        """
        Provide a practical suggestion on reducing or reusing the item.
        
        Args:
            item_description: Description of the item
            category: Classified waste category
            
        Returns:
            Circular economy tip as a string
        """
        # Try to use enhanced tips module if available
        try:
            from circular_economy_tips import CircularEconomyTips
            tips_module = CircularEconomyTips()
            return tips_module.get_contextual_tip(item_description, category)
        except ImportError:
            pass
        
        # Fallback to basic tips
        item_lower = item_description.lower()
        
        # Category-specific tips
        if category == WasteCategory.ORGANIC:
            if 'food' in item_lower:
                return "[TIP] Circular Economy Tip: Consider meal planning to reduce food waste. Leftover food can be composted at home or used in creative recipes. Food scraps can feed a home compost bin that creates nutrient-rich soil for your garden!"
            return "[TIP] Circular Economy Tip: Organic waste can be composted to create nutrient-rich soil. Start a home compost bin or use a community composting program to turn waste into valuable resources!"
        
        elif category == WasteCategory.RECYCLABLE:
            if 'bottle' in item_lower or 'container' in item_lower:
                return "[TIP] Circular Economy Tip: Before recycling, consider reusing! Glass jars make excellent storage containers for food, crafts, or organizing. Plastic bottles can be repurposed as planters or water containers. Reduce waste by choosing reusable alternatives next time!"
            if 'paper' in item_lower or 'cardboard' in item_lower:
                return "[TIP] Circular Economy Tip: Paper and cardboard can be reused for crafts, packaging, or as mulch in gardens. Consider using both sides before recycling, and opt for digital alternatives when possible to reduce paper consumption!"
            return "[TIP] Circular Economy Tip: Before recycling, check if the item can be repaired, repurposed, or donated. Many recyclable materials can have a second life with a bit of creativity!"
        
        elif category == WasteCategory.HAZARDOUS:
            return "[TIP] Circular Economy Tip: For hazardous items, consider if there's a take-back program or if the item can be properly refurbished. For batteries, consider rechargeable alternatives. Always prioritize proper disposal through certified hazardous waste facilities."
        
        else:  # GENERAL_LANDFILL
            if 'plastic' in item_lower and 'bag' in item_lower:
                return "[TIP] Circular Economy Tip: Single-use plastic bags can often be reused multiple times. Better yet, switch to reusable cloth or canvas bags for shopping. Many stores offer bag recycling programs too!"
            if 'styrofoam' in item_lower or 'foam' in item_lower:
                return "[TIP] Circular Economy Tip: Avoid Styrofoam when possible - it's difficult to recycle. Choose alternatives like paper or reusable containers. Some shipping stores accept clean Styrofoam for reuse!"
            return "[TIP] Circular Economy Tip: Before throwing this item away, consider if it can be repaired, repurposed, or donated. Many items that seem like trash can find new life with a bit of creativity or through donation centers!"
    
    def get_disposal_instructions(self, category: WasteCategory, local_policy: Optional[Dict] = None) -> str:
        """
        Get disposal instructions based on category and local policy.
        
        Args:
            category: Waste category
            local_policy: Optional local policy information
            
        Returns:
            Disposal instructions
        """
        if local_policy and "instructions" in local_policy:
            return local_policy["instructions"]
        
        instructions = {
            WasteCategory.ORGANIC: "Place in your organic/compost bin. Make sure to remove any non-organic materials like plastic wrappers or stickers.",
            WasteCategory.RECYCLABLE: "Rinse clean if it contained food or liquids, then place in your recycling bin. Check local guidelines for specific recycling rules.",
            WasteCategory.HAZARDOUS: "[WARNING] IMPORTANT: Do NOT place in regular trash. Take to a certified hazardous waste collection facility or use a special collection program. Contact your municipal office for drop-off locations.",
            WasteCategory.GENERAL_LANDFILL: "Place in your general waste/landfill bin. Consider if the item could be reused or recycled before disposal."
        }
        
        return instructions.get(category, "Please check with your local municipal office for specific disposal instructions.")
    
    def process_item(self, item_description: str, item_image_path: Optional[str] = None) -> Dict:
        """
        Main processing function: classify item and provide comprehensive advice.
        
        Args:
            item_description: Description of the item
            item_image_path: Optional path to item image
            
        Returns:
            Dictionary with classification, advice, and tips
        """
        # Privacy reminder
        privacy_reminder = "[PRIVACY] Privacy Note: Please avoid sharing personal information or photos containing sensitive data when using this service."
        
        # Classification
        category, confidence, local_policy = self.classify_item(item_description, item_image_path)
        
        # Check for hazardous items - add strong disclaimer
        safety_disclaimer = ""
        if category == WasteCategory.HAZARDOUS:
            safety_disclaimer = "\n[WARNING] SAFETY WARNING: This item may contain dangerous chemicals or materials. Please seek professional hazardous waste services. Do not attempt to dispose of this item in regular trash or recycling bins."
        
        # Uncertainty disclaimer
        uncertainty_note = ""
        if confidence < 0.7:
            uncertainty_note = "\n[WARNING] Note: I am not 100% sure about your local regulation for this item; please check with your municipal office to confirm the correct disposal method."
        
        # Get disposal instructions
        disposal_instructions = self.get_disposal_instructions(category, local_policy)
        
        # Get circular economy tip
        circular_tip = self.get_circular_economy_tip(item_description, category)
        
        # Build response
        response = {
            "item": item_description,
            "category": category.value,
            "confidence": confidence,
            "disposal_instructions": disposal_instructions,
            "circular_economy_tip": circular_tip,
            "local_policy_applied": local_policy is not None,
            "safety_disclaimer": safety_disclaimer,
            "uncertainty_note": uncertainty_note,
            "privacy_reminder": privacy_reminder
        }
        
        return response
    
    def _safe_print(self, text: str) -> str:
        """
        Safely handle Unicode characters for Windows console compatibility.
        Replaces emojis with ASCII alternatives when needed.
        
        Args:
            text: Text that may contain Unicode characters
            
        Returns:
            Text with emojis replaced for compatibility
        """
        replacements = {
            '🌱': '[ECO]',
            '📋': '[INFO]',
            '💡': '[TIP]',
            '🔒': '[PRIVACY]',
            '⚠️': '[WARNING]',
            '♻️': '[RECYCLE]',
            '🍃': '[ORGANIC]',
            '🗑️': '[WASTE]',
            '━━': '=='
        }
        result = text
        for emoji, replacement in replacements.items():
            result = result.replace(emoji, replacement)
        return result
    
    def format_response(self, response: Dict, use_ascii: bool = False) -> str:
        """
        Format the response in a user-friendly way.
        
        Args:
            response: Response dictionary from process_item
            use_ascii: If True, replace emojis with ASCII alternatives
            
        Returns:
            Formatted string response
        """
        output = f"""
{'=' * 60}
ECOGUIDE AI - Waste Classification
{'=' * 60}

Item: {response['item']}
Category: {response['category']}
Confidence: {response['confidence']:.0%}

DISPOSAL INSTRUCTIONS:
{response['disposal_instructions']}
{response['safety_disclaimer']}
{response['uncertainty_note']}

{response['circular_economy_tip']}

{response['privacy_reminder']}
{'=' * 60}
"""
        if use_ascii:
            output = self._safe_print(output)
        return output


def main():
    """Example usage of EcoGuide AI"""
    import sys
    import os
    
    # Initialize EcoGuide AI
    eco_guide = EcoGuideAI()
    
    # Detect if we're on Windows and might have encoding issues
    use_ascii = sys.platform == 'win32' and os.getenv('PYTHONIOENCODING') != 'utf-8'
    
    print("Welcome to EcoGuide AI - Your Municipal Waste Management Assistant!")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        item = input("Describe the item you want to dispose of: ").strip()
        
        if item.lower() in ['quit', 'exit', 'q']:
            print("Thank you for using EcoGuide AI! Together, we're building a more sustainable future.")
            break
        
        if not item:
            continue
        
        # Process the item
        response = eco_guide.process_item(item)
        
        # Display formatted response (use ASCII on Windows if needed)
        try:
            print(eco_guide.format_response(response))
        except UnicodeEncodeError:
            print(eco_guide.format_response(response, use_ascii=True))
        print()


if __name__ == "__main__":
    main()

