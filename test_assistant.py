"""
Test script to demonstrate AI Assistant functionality
"""
from ai_assistant import AIAssistant
import sys

def test_assistant():
    """Test various assistant commands"""
    print("=" * 60)
    print("AI Assistant - Test Run")
    print("=" * 60)
    print()
    
    # Initialize assistant
    assistant = AIAssistant(language="en")
    
    # Test commands
    test_commands = [
        "help",
        "add note Test Note This is a test note content",
        "show notes",
        "add todo Test task with high priority",
        "add todo Another task",
        "show todos",
        "language ta",
        "help",
        "language en",
    ]
    
    print("Testing various commands:\n")
    print("-" * 60)
    
    for i, command in enumerate(test_commands, 1):
        print(f"\n[{i}] Command: {command}")
        print("-" * 60)
        try:
            response = assistant.process_command(command)
            print(f"Response: {response}")
        except Exception as e:
            print(f"Error: {str(e)}")
        print()
    
    print("=" * 60)
    print("Test completed!")
    print("=" * 60)

if __name__ == "__main__":
    try:
        test_assistant()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user")
    except Exception as e:
        print(f"\nError running test: {str(e)}")
        import traceback
        traceback.print_exc()

