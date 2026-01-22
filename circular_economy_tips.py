"""
Circular Economy Tips Module
Provides context-aware suggestions for reducing, reusing, and repurposing items
"""

from typing import Dict, List
from ecoguide_ai import WasteCategory


class CircularEconomyTips:
    """
    Manages circular economy tips and suggestions for waste reduction.
    """
    
    def __init__(self):
        """Initialize with comprehensive tip database."""
        self.tips_database = self._initialize_tips_database()
    
    def _initialize_tips_database(self) -> Dict:
        """Initialize the tips database with categorized suggestions."""
        return {
            WasteCategory.ORGANIC: {
                "food_waste": [
                    "Plan meals ahead to reduce food waste. Use apps to track expiration dates.",
                    "Compost food scraps at home or use community composting programs.",
                    "Get creative with leftovers - many dishes can be transformed into new meals.",
                    "Freeze excess food before it spoils to extend its life.",
                    "Share excess food with neighbors or use food-sharing apps."
                ],
                "garden_waste": [
                    "Create a home compost pile for yard waste and garden trimmings.",
                    "Use fallen leaves as natural mulch for your garden.",
                    "Grass clippings can be left on the lawn as natural fertilizer.",
                    "Turn garden waste into valuable compost for next season's planting."
                ],
                "general": [
                    "Organic waste can be composted to create nutrient-rich soil.",
                    "Many organic materials break down naturally and enrich the soil.",
                    "Consider starting a worm composting bin for kitchen scraps."
                ]
            },
            WasteCategory.RECYCLABLE: {
                "containers": [
                    "Glass jars make excellent storage containers for food, spices, or crafts.",
                    "Plastic containers can be repurposed as planters, organizers, or storage boxes.",
                    "Metal cans can be cleaned and used for storing small items or as planters.",
                    "Before recycling, consider if the container can serve another purpose."
                ],
                "paper": [
                    "Use both sides of paper before recycling.",
                    "Shredded paper can be used as packing material or compost.",
                    "Newspaper can be used for cleaning windows or as wrapping paper.",
                    "Cardboard boxes can be reused for storage or shipping.",
                    "Consider digital alternatives to reduce paper consumption."
                ],
                "textiles": [
                    "Clothing and textiles can be donated, repaired, or upcycled.",
                    "Turn old t-shirts into cleaning rags or craft materials.",
                    "Many organizations accept textile donations for reuse.",
                    "Consider buying second-hand to extend the life of textiles."
                ],
                "general": [
                    "Before recycling, ask: Can this be repaired? Can this be reused? Can this be donated?",
                    "Many recyclable items can find a second life with creativity.",
                    "Choose products with minimal packaging to reduce waste at the source."
                ]
            },
            WasteCategory.HAZARDOUS: {
                "batteries": [
                    "Switch to rechargeable batteries to reduce waste.",
                    "Properly dispose of batteries at designated collection points.",
                    "Consider solar-powered alternatives for outdoor devices.",
                    "Many battery types can be recycled to recover valuable materials."
                ],
                "electronics": [
                    "Repair electronics when possible instead of replacing them.",
                    "Donate working electronics to schools, charities, or community centers.",
                    "Use manufacturer take-back programs for proper recycling.",
                    "Consider buying refurbished electronics to extend product life."
                ],
                "chemicals": [
                    "Buy only what you need to avoid storing excess chemicals.",
                    "Share unused chemicals with neighbors or community groups when safe.",
                    "Use natural alternatives when possible (e.g., vinegar for cleaning).",
                    "Proper disposal prevents environmental contamination."
                ],
                "general": [
                    "Always prioritize proper disposal through certified facilities.",
                    "Never mix different types of hazardous waste.",
                    "Consider alternatives that reduce the need for hazardous materials."
                ]
            },
            WasteCategory.GENERAL_LANDFILL: {
                "plastic_bags": [
                    "Reuse plastic bags multiple times before disposal.",
                    "Switch to reusable cloth or canvas bags for shopping.",
                    "Many stores offer bag recycling programs - use them!",
                    "Plastic bags can be repurposed as small trash can liners."
                ],
                "styrofoam": [
                    "Avoid Styrofoam when possible - choose alternatives like paper or reusable containers.",
                    "Some shipping stores accept clean Styrofoam for reuse.",
                    "Styrofoam can sometimes be repurposed for insulation or crafts.",
                    "Choose products with minimal or recyclable packaging."
                ],
                "mixed_materials": [
                    "Items with mixed materials are hard to recycle - choose simpler alternatives.",
                    "Separate materials when possible before disposal.",
                    "Consider if components can be removed and recycled separately.",
                    "Choose products designed for easy disassembly and recycling."
                ],
                "general": [
                    "Before throwing away, ask: Can this be repaired? Can this be repurposed? Can this be donated?",
                    "Many items that seem like trash can find new life with creativity.",
                    "Consider buying second-hand or borrowing items you rarely use.",
                    "Support companies that design products for circularity and repairability."
                ]
            }
        }
    
    def get_contextual_tip(self, item_description: str, category: WasteCategory) -> str:
        """
        Get a contextual circular economy tip based on item and category.
        
        Args:
            item_description: Description of the item
            category: Waste category
            
        Returns:
            A relevant circular economy tip
        """
        item_lower = item_description.lower()
        category_tips = self.tips_database.get(category, {})
        
        # Try to match specific item types
        if category == WasteCategory.ORGANIC:
            if any(word in item_lower for word in ['food', 'leftover', 'meal']):
                tips = category_tips.get("food_waste", [])
            elif any(word in item_lower for word in ['garden', 'yard', 'grass', 'leaf']):
                tips = category_tips.get("garden_waste", [])
            else:
                tips = category_tips.get("general", [])
        
        elif category == WasteCategory.RECYCLABLE:
            if any(word in item_lower for word in ['bottle', 'jar', 'container', 'can']):
                tips = category_tips.get("containers", [])
            elif any(word in item_lower for word in ['paper', 'cardboard', 'newspaper']):
                tips = category_tips.get("paper", [])
            elif any(word in item_lower for word in ['cloth', 'textile', 'fabric', 'clothing']):
                tips = category_tips.get("textiles", [])
            else:
                tips = category_tips.get("general", [])
        
        elif category == WasteCategory.HAZARDOUS:
            if any(word in item_lower for word in ['battery', 'batteries']):
                tips = category_tips.get("batteries", [])
            elif any(word in item_lower for word in ['electronic', 'computer', 'phone', 'device']):
                tips = category_tips.get("electronics", [])
            elif any(word in item_lower for word in ['chemical', 'paint', 'solvent', 'cleaner']):
                tips = category_tips.get("chemicals", [])
            else:
                tips = category_tips.get("general", [])
        
        else:  # GENERAL_LANDFILL
            if any(word in item_lower for word in ['plastic bag', 'shopping bag']):
                tips = category_tips.get("plastic_bags", [])
            elif any(word in item_lower for word in ['styrofoam', 'foam', 'polystyrene']):
                tips = category_tips.get("styrofoam", [])
            elif any(word in item_lower for word in ['mixed', 'composite']):
                tips = category_tips.get("mixed_materials", [])
            else:
                tips = category_tips.get("general", [])
        
        # Return first tip (could be randomized in future)
        if tips:
            return f"[TIP] Circular Economy Tip: {tips[0]}"
        else:
            return "[TIP] Circular Economy Tip: Consider if this item can be reused, repaired, or repurposed before disposal!"

