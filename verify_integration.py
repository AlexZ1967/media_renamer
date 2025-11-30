#!/usr/bin/env python3
"""
Verification script for Qwen2.5-VL integration.
Checks all requirements and validates the setup.
"""

import sys
import os
from pathlib import Path

def print_section(title):
    """Print a formatted section header."""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)

def check_python_version():
    """Check Python version."""
    print_section("Python Version Check")
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    print(f"  Python: {version_str}")
    if version.major == 3 and version.minor >= 8:
        print("  ✅ Python version OK")
        return True
    else:
        print("  ❌ Python 3.8+ required")
        return False

def check_packages():
    """Check if required packages are installed."""
    print_section("Required Packages Check")
    
    required = {
        'torch': 'PyTorch',
        'transformers': 'Transformers',
        'PIL': 'Pillow',
        'cv2': 'OpenCV',
        'numpy': 'NumPy',
        'accelerate': 'Accelerate',
        'qwen_vl_utils': 'Qwen VL Utils (⭐ NEW)',
    }
    
    all_ok = True
    for module, name in required.items():
        try:
            __import__(module)
            print(f"  ✅ {name:30} installed")
        except ImportError:
            print(f"  ❌ {name:30} NOT installed")
            all_ok = False
    
    return all_ok

def check_pytorch():
    """Check PyTorch setup (GPU/CPU)."""
    print_section("PyTorch Configuration Check")
    
    try:
        import torch
        print(f"  PyTorch Version: {torch.__version__}")
        
        if torch.cuda.is_available():
            print(f"  ✅ CUDA Available: Yes")
            print(f"  Device: {torch.cuda.get_device_name(0)}")
            print(f"  CUDA Version: {torch.version.cuda}")
            print(f"  GPU Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
            return True
        else:
            print(f"  ⚠️  CUDA Available: No (CPU mode)")
            return True  # CPU is OK, just slower
    except Exception as e:
        print(f"  ❌ Error: {e}")
        return False

def check_hf_cache():
    """Check Hugging Face cache for Qwen model."""
    print_section("Hugging Face Cache Check")
    
    cache_dir = Path.home() / ".cache" / "huggingface" / "hub"
    qwen_cache = cache_dir / "models--Qwen--Qwen2.5-VL-7B-Instruct"
    
    print(f"  Cache directory: {cache_dir}")
    
    if qwen_cache.exists():
        print(f"  ✅ Qwen2.5-VL found in cache")
        
        # Count shards
        shards = list(qwen_cache.glob("**/model-*.safetensors"))
        if shards:
            print(f"  ✅ Model shards found: {len(shards)}")
            total_size = sum(f.stat().st_size for f in shards) / 1024**3
            print(f"  ✅ Total size: {total_size:.2f} GB")
            return True
        else:
            print(f"  ⚠️  Model shards not found (may need to download)")
            return False
    else:
        print(f"  ⚠️  Qwen2.5-VL not in cache yet")
        print(f"  First load will download model automatically")
        return True  # Will download on first use

def check_open_models():
    """Check open_models.py implementation."""
    print_section("open_models.py Implementation Check")
    
    open_models_file = Path("open_models.py")
    if not open_models_file.exists():
        print(f"  ❌ open_models.py not found")
        return False
    
    content = open_models_file.read_text()
    
    checks = {
        "QwenVLModel class": "class QwenVLModel",
        "Qwen2_5_VLForConditionalGeneration": "Qwen2_5_VLForConditionalGeneration",
        "apply_chat_template": "apply_chat_template",
        "qwen_vl_utils import": "from qwen_vl_utils",
    }
    
    all_ok = True
    for check_name, pattern in checks.items():
        if pattern in content:
            print(f"  ✅ {check_name:40} ✓")
        else:
            print(f"  ❌ {check_name:40} missing")
            all_ok = False
    
    return all_ok

def check_test_files():
    """Check if test files exist."""
    print_section("Test Files Check")
    
    tests = {
        "test_qwen_full_pipeline.py": "Full pipeline test",
        "test_qwen_load_diagnostic.py": "Diagnostic test",
    }
    
    all_ok = True
    for filename, description in tests.items():
        if Path(filename).exists():
            print(f"  ✅ {filename:40} ({description})")
        else:
            print(f"  ❌ {filename:40} NOT found")
            all_ok = False
    
    return all_ok

def check_requirements():
    """Check requirements.txt for Qwen."""
    print_section("Requirements.txt Check")
    
    req_file = Path("requirements.txt")
    if not req_file.exists():
        print(f"  ❌ requirements.txt not found")
        return False
    
    content = req_file.read_text()
    
    if "qwen_vl_utils" in content:
        print(f"  ✅ qwen_vl_utils in requirements.txt")
        return True
    else:
        print(f"  ❌ qwen_vl_utils NOT in requirements.txt")
        return False

def main():
    """Run all checks."""
    print("\n" + "🔍 " * 40)
    print("  QWEN2.5-VL INTEGRATION VERIFICATION")
    print("🔍 " * 40)
    
    results = {}
    
    results["Python Version"] = check_python_version()
    results["Required Packages"] = check_packages()
    results["PyTorch Setup"] = check_pytorch()
    results["HF Cache"] = check_hf_cache()
    results["open_models.py"] = check_open_models()
    results["Test Files"] = check_test_files()
    results["requirements.txt"] = check_requirements()
    
    # Summary
    print_section("SUMMARY")
    
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    
    for check, result in results.items():
        status = "✅" if result else "❌"
        print(f"  {status} {check:40} {'PASS' if result else 'FAIL'}")
    
    print(f"\n  {passed}/{total} checks passed")
    
    if passed == total:
        print("\n✅ ✅ ✅ ALL CHECKS PASSED - READY FOR PRODUCTION! ✅ ✅ ✅\n")
        return 0
    elif passed >= total - 2:
        print("\n⚠️  MOSTLY OK - Some warnings but should work\n")
        return 1
    else:
        print("\n❌ ISSUES FOUND - Please fix and retry\n")
        return 2

if __name__ == "__main__":
    sys.exit(main())
