import base64
import json
import argparse
import sys

def decode_jwt(token):
    print(f"--- JWT Security Analyzer ---")
    print(f"Original Token:\n{token}\n")
    
    parts = token.split('.')
    if len(parts) != 3:
        print("[!] Error: Invalid JWT format. Expected 3 parts separated by dots.")
        sys.exit(1)
        
    header_b64, payload_b64, signature_b64 = parts
    
    def pad_b64(data):
        return data + '=' * (-len(data) % 4)
        
    try:
        header = json.loads(base64.urlsafe_b64decode(pad_b64(header_b64)).decode('utf-8'))
        payload = json.loads(base64.urlsafe_b64decode(pad_b64(payload_b64)).decode('utf-8'))
    except Exception as e:
        print(f"[!] Error decoding base64/JSON: {e}")
        sys.exit(1)
        
    print("[*] Decoded Header:")
    print(json.dumps(header, indent=2))
    print("\n[*] Decoded Payload:")
    print(json.dumps(payload, indent=2))
    
    print("\n[*] Security Checks:")
    
    # Check 1: Algorithm
    alg = header.get("alg", "NONE")
    if alg.upper() == "NONE":
        print("  [CRITICAL] Algorithm set to 'none'. Token may bypass signature validation!")
    elif alg.upper() == "HS256":
        print("  [INFO] Algorithm is HS256 (Symmetric). Ensure the secret key is strong and not brute-forceable.")
    elif alg.upper() == "RS256":
        print("  [INFO] Algorithm is RS256 (Asymmetric). Ensure the public key is trusted.")
        
    # Check 2: Expiration
    if "exp" not in payload:
        print("  [WARNING] Token payload missing 'exp' (expiration) claim. Token lives forever.")
    
    # Check 3: Sensitive Data
    sensitive_keys = ['password', 'ssn', 'credit_card', 'secret']
    for key in payload.keys():
        if any(s in key.lower() for s in sensitive_keys):
            print(f"  [WARNING] Potential sensitive data found in claim: '{key}'")
            
    print("\n-----------------------------")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Decode and analyze JWTs for security misconfigurations.")
    parser.add_argument("token", help="The JWT string to analyze")
    args = parser.parse_args()
    
    decode_jwt(args.token)
