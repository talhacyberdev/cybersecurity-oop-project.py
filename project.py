import time
import random

# 1. ENCAPSULATION & BASE CLASS
class CyberTool:
    def __init__(self, name, version):
        self.name = name
        self.version = version
        # __ status ko private rakh raha hai (Encapsulation)
        self.__tool_status = "Ready" 

    def get_status(self):
        return self.__tool_status

    def _set_status(self, status):
        self.__tool_status = status

    # Base method jise baqi classes override karengi (Polymorphism)
    def start_operation(self, target):
        print(f"\n[+] Starting {self.name} v{self.version} on target: {target}")


# 2. INHERITANCE (Port Scanner inherits from CyberTool)
class PortScanner(CyberTool):
    def __init__(self, name, version, stealth_mode=False):
        super().__init__(name, version)
        self.stealth_mode = stealth_mode

    # POLYMORPHISM (Overriding the base class method)
    def start_operation(self, target):
        super().start_operation(target)
        self._set_status("Scanning")
        print(f"[*] Mode: {'Stealth (SYN) Scan' if self.stealth_mode else 'Regular Scan'}")
        print("[*] Scanning common ports...")
        
        time.sleep(1.5) # Fake delay
        
        # Simulated open ports
        ports = [21, 22, 80, 443]
        found_ports = [p for p in ports if random.choice([True, False])]
        
        if found_ports:
            for port in found_ports:
                print(f"   [!] Port {port} is OPEN!")
        else:
            print("   [-] No open ports found.")
            
        self._set_status("Completed")


# 3. ANOTHER INHERITANCE (Password Cracker inherits from CyberTool)
class PasswordCracker(CyberTool):
    def __init__(self, name, version, wordlist_size):
        super().__init__(name, version)
        self.wordlist_size = wordlist_size

    # POLYMORPHISM (Overriding the base class method again)
    def start_operation(self, target):
        super().start_operation(target)
        self._set_status("Cracking")
        print(f"[*] Loading wordlist with {self.wordlist_size} passwords...")
        
        time.sleep(1)
        print(f"[*] Attempting brute force against user: {target}...")
        time.sleep(1.5)
        
        if random.choice([True, False]):
            print("   [SUCCESS] Password found: 'Admin@123'")
        else:
            print("   [FAILED] Password not in wordlist.")
            
        self._set_status("Completed")


# --- Execution (Objects Creation) ---
if __name__ == "__main__":
    print("=== CYBERSECURITY TOOLKIT SIMULATOR ===")
    
    # Port Scanner Object
    nmap_sim = PortScanner("NetScan", "2.1", stealth_mode=True)
    nmap_sim.start_operation("192.168.1.1")
    print(f"Tool Status: {nmap_sim.get_status()}")
    
    print("-" * 40)
    
    # Password Cracker Object
    brute_sim = PasswordCracker("HashCracker", "1.0", wordlist_size=5000)
    brute_sim.start_operation("admin_account")
    print(f"Tool Status: {brute_sim.get_status()}")
