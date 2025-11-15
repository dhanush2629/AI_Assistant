"""
Test search functionality with links
"""
from ai_assistant import AIAssistant
import sys

# Set UTF-8 encoding for Windows
if sys.platform == 'win32':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def test_searches():
    print("=" * 70)
    print("TESTING SEARCH FUNCTIONALITY WITH LINKS")
    print("=" * 70)
    print()
    
    assistant = AIAssistant(language="en")
    
    print("[TEST 1] YouTube Search")
    print("-" * 70)
    print("Command: youtube search python tutorial")
    print()
    try:
        response = assistant.process_command("youtube search python tutorial")
        print(response)
    except Exception as e:
        print(f"Error: {str(e)}")
    
    print("\n" + "=" * 70)
    print("[TEST 2] Google Search")
    print("-" * 70)
    print("Command: google search artificial intelligence")
    print()
    try:
        response = assistant.process_command("google search artificial intelligence")
        print(response)
    except Exception as e:
        print(f"Error: {str(e)}")
    
    print("\n" + "=" * 70)
    print("Search tests completed!")
    print("=" * 70)
    print("\nNote: Links should automatically open in your default browser.")
    print("The first result from each search will be opened automatically.")

if __name__ == "__main__":
    try:
        test_searches()
    except KeyboardInterrupt:
        print("\n\nTest interrupted")
    except Exception as e:
        print(f"\nError: {str(e)}")
        import traceback
        traceback.print_exc()

