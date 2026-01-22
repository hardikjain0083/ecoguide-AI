"""
Example Usage of EcoGuide AI
Demonstrates various use cases and features
"""

from ecoguide_ai import EcoGuideAI


def example_basic_usage():
    """Basic usage example"""
    print("=" * 60)
    print("EXAMPLE 1: Basic Usage")
    print("=" * 60)
    
    eco_guide = EcoGuideAI()
    
    items = [
        "plastic water bottle",
        "used AA battery",
        "leftover pizza",
        "glass jar with lid",
        "styrofoam container"
    ]
    
    for item in items:
        print(f"\nProcessing: {item}")
        response = eco_guide.process_item(item)
        try:
            print(eco_guide.format_response(response))
        except UnicodeEncodeError:
            print(eco_guide.format_response(response, use_ascii=True))
        print()


def example_with_local_policy():
    """Example showing how local policies are prioritized"""
    print("=" * 60)
    print("EXAMPLE 2: Local Policy Priority (RAG)")
    print("=" * 60)
    
    eco_guide = EcoGuideAI()
    
    # Items that might have local policy rules
    items_with_policies = [
        "plastic bottles",
        "batteries",
        "food waste",
        "pizza boxes"
    ]
    
    for item in items_with_policies:
        response = eco_guide.process_item(item)
        print(f"\nItem: {item}")
        print(f"Local Policy Applied: {response['local_policy_applied']}")
        print(f"Category: {response['category']}")
        print()


def example_hazardous_materials():
    """Example showing safety disclaimers for hazardous materials"""
    print("=" * 60)
    print("EXAMPLE 3: Hazardous Materials Safety")
    print("=" * 60)
    
    eco_guide = EcoGuideAI()
    
    hazardous_items = [
        "lithium battery",
        "old paint can",
        "expired medicine",
        "mercury thermometer"
    ]
    
    for item in hazardous_items:
        response = eco_guide.process_item(item)
        if response['category'] == 'Hazardous':
            print(f"\n[HAZARDOUS ITEM]: {item}")
            print(response['safety_disclaimer'])
            print(response['disposal_instructions'])
        print()


def example_circular_economy():
    """Example focusing on circular economy tips"""
    print("=" * 60)
    print("EXAMPLE 4: Circular Economy Tips")
    print("=" * 60)
    
    eco_guide = EcoGuideAI()
    
    items = [
        "glass jar",
        "newspaper",
        "food scraps",
        "plastic shopping bag"
    ]
    
    for item in items:
        response = eco_guide.process_item(item)
        print(f"\nItem: {item}")
        print(response['circular_economy_tip'])
        print()


def main():
    """Run all examples"""
    print("\nECOGUIDE AI - Example Usage Demonstrations\n")
    
    example_basic_usage()
    example_with_local_policy()
    example_hazardous_materials()
    example_circular_economy()
    
    print("\n" + "=" * 60)
    print("All examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

