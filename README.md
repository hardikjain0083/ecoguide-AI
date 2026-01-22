# 🌱 EcoGuide AI - Municipal Waste Management Assistant

EcoGuide AI is an intelligent assistant specialized in municipal waste management and the circular economy. It helps users bridge the gap between complex sustainability policies and daily waste-sorting actions, supporting **SDG 12: Responsible Consumption and Production**.

## 🎯 Core Features

### 1. **Intelligent Classification**
- Classifies items into four categories:
  - 🍃 **Organic** - Food waste, garden waste, compostable materials
  - ♻️ **Recyclable** - Paper, plastic, glass, metal containers
  - ⚠️ **Hazardous** - Batteries, chemicals, electronics, medical waste
  - 🗑️ **General Landfill** - Non-recyclable, non-hazardous waste

### 2. **Localized Advice (RAG Simulation)**
- Prioritizes information from the **Local Waste Policy Database**
- Ensures accuracy by checking municipal-specific rules first
- Falls back to general guidelines when local rules aren't available

### 3. **Circular Economy Tips**
- Provides practical suggestions for every item:
  - How to avoid using the item in the future
  - How to reuse or repurpose before disposal
  - Ways to reduce waste at the source

### 4. **Responsible AI Features**
- **Transparency**: Clearly states when uncertain about local regulations
- **Safety**: Strong disclaimers for hazardous materials
- **Privacy**: Reminds users about data protection

## 📋 Installation

1. **Clone or download this repository**

2. **Ensure Python 3.7+ is installed**
   ```bash
   python --version
   ```

3. **No external dependencies required!** 
   The system uses only Python standard library.

   (Optional: For future image processing features, install Pillow)
   ```bash
   pip install pillow
   ```

## 🚀 Quick Start

### Basic Usage

```python
from ecoguide_ai import EcoGuideAI

# Initialize the assistant
eco_guide = EcoGuideAI()

# Process an item
response = eco_guide.process_item("plastic water bottle")

# Display formatted response
print(eco_guide.format_response(response))
```

### Interactive Mode

Run the interactive command-line interface:

```bash
python ecoguide_ai.py
```

Then describe items you want to dispose of:
```
Describe the item you want to dispose of: used battery
Describe the item you want to dispose of: leftover pizza
Describe the item you want to dispose of: glass jar
```

## 📁 Project Structure

```
IBM/
├── ecoguide_ai.py              # Main EcoGuide AI class
├── circular_economy_tips.py    # Enhanced circular economy tips module
├── local_waste_policy_db.json  # Local waste policy database (customize for your area)
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔧 Customization

### Local Waste Policy Database

Edit `local_waste_policy_db.json` to add your municipality's specific rules:

```json
{
  "municipality": "Your City",
  "policies": {
    "plastic bottles": {
      "category": "RECYCLABLE",
      "instructions": "Your local instructions here...",
      "special_notes": "Any special considerations"
    }
  }
}
```

### Adding Custom Tips

Modify `circular_economy_tips.py` to add more contextual suggestions for your community.

## 📖 Example Output

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌱 ECOGUIDE AI - Waste Classification
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Item: used battery
Category: Hazardous
Confidence: 95%

📋 DISPOSAL INSTRUCTIONS:
⚠️ IMPORTANT: Do NOT place in regular trash. Take to a certified 
hazardous waste collection facility or use a special collection program. 
Contact your municipal office for drop-off locations.

⚠️ SAFETY WARNING: This item may contain dangerous chemicals or materials. 
Please seek professional hazardous waste services. Do not attempt to 
dispose of this item in regular trash or recycling bins.

💡 Circular Economy Tip: Switch to rechargeable batteries to reduce waste. 
Properly dispose of batteries at designated collection points.

🔒 Privacy Note: Please avoid sharing personal information or photos 
containing sensitive data when using this service.
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

## 🎓 How It Works

1. **Classification**: Analyzes item description using keyword matching and pattern recognition
2. **RAG (Retrieval-Augmented Generation)**: Searches local policy database first for accurate, location-specific rules
3. **Circular Economy Analysis**: Provides context-aware suggestions based on item type and category
4. **Safety Checks**: Applies responsible AI constraints for hazardous materials

## ⚠️ Important Disclaimers

- **Local Regulations**: Always verify with your municipal office for the most current disposal rules
- **Hazardous Materials**: Never dispose of dangerous chemicals or medical waste without professional services
- **Uncertainty**: The system will clearly indicate when it's unsure about local regulations

## 🌍 Supporting SDG 12

This tool directly supports **Sustainable Development Goal 12: Responsible Consumption and Production** by:
- Promoting proper waste sorting and disposal
- Encouraging reuse and reduction strategies
- Providing accessible information to bridge policy gaps
- Supporting circular economy principles

## 🔮 Future Enhancements

- Image recognition for item classification
- Multi-language support
- Integration with municipal waste management APIs
- Mobile app interface
- Community sharing features
- Waste tracking and analytics

## 📝 License

This project is provided as-is for educational and community use.

## 🤝 Contributing

Feel free to customize the local waste policy database for your municipality and share improvements!

---

**Together, we're building a more sustainable future! 🌍♻️**

