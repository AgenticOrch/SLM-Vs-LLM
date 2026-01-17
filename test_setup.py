"""
Test script to verify the multi-agent system setup
"""
import sys
import json

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from agents.coordinator_agent import CoordinatorAgent
        from agents.triage_agent import TriageAgent
        from agents.calendar_agent import CalendarAgent
        from agents.expense_agent import ExpenseAgent
        from agents.response_agent import ResponseAgent
        from agents.creative_agent import CreativeAgent
        from models.slm_handler import SLMHandler
        from models.llm_handler import LLMHandler
        from workflow.message_bus import MessageBus
        from utils.metrics import MetricsCollector
        print("✅ All imports successful")
        return True
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False

def test_ollama_connection():
    """Test connection to Ollama"""
    print("\nTesting Ollama connection...")
    try:
        import ollama
        # Try to list models
        models = ollama.list()
        print(f"✅ Connected to Ollama")
        print(f"   Available models: {len(models.get('models', []))}")

        # Check for required models
        model_names = [m['name'] for m in models.get('models', [])]
        required = ['qwen2.5:3b', 'llama3.2:latest']

        for model in required:
            if any(model in name for name in model_names):
                print(f"   ✅ Found {model}")
            else:
                print(f"   ⚠️  Missing {model} - run: ollama pull {model}")

        return True
    except Exception as e:
        print(f"❌ Ollama connection error: {e}")
        print("   Make sure Ollama is running: ollama serve")
        return False

def test_sample_data():
    """Test that sample data exists and is valid"""
    print("\nTesting sample data...")
    try:
        with open('data/sample_emails.json', 'r') as f:
            emails = json.load(f)

        print(f"✅ Sample data loaded")
        print(f"   Email count: {len(emails)}")

        # Validate structure
        for i, email in enumerate(emails[:3], 1):
            if all(key in email for key in ['id', 'subject', 'body']):
                print(f"   ✅ Email {i} structure valid")
            else:
                print(f"   ⚠️  Email {i} missing required fields")

        return True
    except Exception as e:
        print(f"❌ Sample data error: {e}")
        return False

def test_agent_initialization():
    """Test that agents can be initialized"""
    print("\nTesting agent initialization...")
    try:
        from agents.coordinator_agent import CoordinatorAgent
        from agents.triage_agent import TriageAgent

        coordinator = CoordinatorAgent()
        triage = TriageAgent()

        print(f"✅ Coordinator agent initialized: {coordinator.name}")
        print(f"✅ Triage agent initialized: {triage.name}")

        return True
    except Exception as e:
        print(f"❌ Agent initialization error: {e}")
        return False

def test_quick_inference():
    """Test a quick inference to verify everything works"""
    print("\nTesting quick inference (this may take a moment)...")
    try:
        from models.slm_handler import SLMHandler

        slm = SLMHandler()
        result = slm.generate(
            "Say 'hello' in one word",
            "You are a helpful assistant.",
            format="text"
        )

        if result.get('success'):
            print(f"✅ SLM inference successful")
            print(f"   Response: {result['response'][:50]}...")
            print(f"   Latency: {result['latency']:.3f}s")
            print(f"   Cost: ${result['cost']:.6f}")
            return True
        else:
            print(f"❌ SLM inference failed: {result.get('error')}")
            return False

    except Exception as e:
        print(f"❌ Inference error: {e}")
        return False

def main():
    """Run all tests"""
    print("="*70)
    print("🧪 Multi-Agent Email System - Setup Test")
    print("="*70)

    tests = [
        ("Imports", test_imports),
        ("Ollama Connection", test_ollama_connection),
        ("Sample Data", test_sample_data),
        ("Agent Initialization", test_agent_initialization),
        ("Quick Inference", test_quick_inference)
    ]

    results = []
    for name, test_func in tests:
        result = test_func()
        results.append((name, result))

    # Summary
    print("\n" + "="*70)
    print("📊 Test Summary")
    print("="*70)

    passed = sum(1 for _, result in results if result)
    total = len(results)

    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status} - {name}")

    print(f"\nTotal: {passed}/{total} tests passed")

    if passed == total:
        print("\n🎉 All tests passed! Your system is ready to use.")
        print("\nNext steps:")
        print("  1. Run: python main_multi_agent.py")
        print("  2. Run: python visualize_agents.py")
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("  - Install dependencies: pip install -r requirements.txt")
        print("  - Start Ollama: ollama serve")
        print("  - Pull models: ollama pull qwen2.5:3b && ollama pull llama3.2:latest")

    print("="*70 + "\n")

if __name__ == "__main__":
    main()
