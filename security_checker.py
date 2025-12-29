import requests

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Content-Type-Options",
    "X-Frame-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
    "Permissions-Policy"
]

def check_website(url):
    try:
        response = requests.get(url, timeout=5)
        print(f"\n[+] Website is UP: {url}")
        print(f"[+] Status Code: {response.status_code}\n")

        print("Security Headers Check:")
        for header in SECURITY_HEADERS:
            if header in response.headers:
                print(f"  ✔ {header}: PRESENT")
            else:
                print(f"  ✘ {header}: MISSING")

    except requests.exceptions.RequestException as e:
        print(f"\n[-] Website is DOWN or unreachable: {url}")
        print(f"Error: {e}")

if __name__ == "__main__":
    print("=== Website Security Checker ===")
    website = input("Enter website URL (https://example.com): ")
    check_website(website)
