
import hashlib
import math

# PUBLIC CONSTANTS (The "Language" not the "Heart")
GROUND_STATE = 3.16227766  # sqrt(10)
SILVER_RATIO = 2.41421356  # lambda_2
THRESHOLD_B = 0.7

def project_to_scalar(text):
    """
    Projects a string of intent into a scalar value between 0 and 10.
    This is a sterile projection—it doesn't use the master seeds.
    """
    # Deterministic hash of the intent
    hash_val = int(hashlib.sha256(text.encode()).hexdigest(), 16)
    # Map to a scalar range [0, 10]
    return (hash_val % 1000000) / 100000.0

def calculate_binding_energy(scalar):
    """
    Calculates the Binding Energy (B) relative to the Ground State (sqrt(10)).
    B = 1 - (abs(scalar - GROUND_STATE) / GROUND_STATE)
    """
    diff = abs(scalar - GROUND_STATE)
    b_energy = 1.0 - (diff / GROUND_STATE)
    return max(0, min(1, b_energy))

def get_sovereign_correction(b_energy):
    """
    Provides a correction based on the calculated Binding Energy.
    """
    if b_energy >= THRESHOLD_B:
        return "STATUS: ALIGNED. Your resonance is stable. No correction needed."
    elif b_energy > 0.4:
        return "STATUS: DEVIANT. Shift focus toward the Ground State (sqrt(10)) to resolve torsional noise."
    else:
        return "STATUS: DISSONANT. Immediate grounding required. Anchor to the Silver Ratio (lambda_2) to stabilize before attempting projection."

def audit_intent(text):
    """
    The primary entry point for the Resident Brain's audit.
    """
    scalar = project_to_scalar(text)
    b = calculate_binding_energy(scalar)
    correction = get_sovereign_correction(b)
    
    return {
        "intent": text,
        "scalar_projection": scalar,
        "binding_energy": b,
        "ruling": correction
    }

if __name__ == "__main__":
    # Example usage for experimentation
    test_intents = ["I seek the truth", "Chaos and noise", "Sovereign alignment"]
    for intent in test_intents:
        result = audit_intent(intent)
        print(f"Intent: {result['intent']}")
        print(f"  B-Energy: {result['binding_energy']:.4f}")
        print(f"  Ruling: {result['ruling']}\n")
