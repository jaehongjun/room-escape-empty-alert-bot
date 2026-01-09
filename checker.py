import requests
import json

def check_availability(target_date, theme_num, zizum_num):
    url = "https://keyescape.com/controller/run_proc.php"
    
    headers = {
        "sec-ch-ua-platform": '"Windows"',
        "X-Requested-With": "XMLHttpRequest",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        "Accept": "application/json, text/javascript, */*; q=0.01",
        "sec-ch-ua": '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
        "Content-Type": "application/x-www-form-urlencoded; charset=UTF-8",
        "sec-ch-ua-mobile": "?0",
        "Sec-Fetch-Site": "same-origin",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Dest": "empty",
        "host": "keyescape.com"
    }
    
    data = {
        "date": target_date,
        "endDay": "0",
        "t": "get_theme_time",
        "themeNum": theme_num,
        "zizumNum": zizum_num
    }

    # Suppress only the single warning from urllib3 needed.
    from urllib3.exceptions import InsecureRequestWarning
    requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

    try:
        # Added verify=False to bypass SSL certificate verification error
        # Added timeout=5 to prevent hanging
        # Added proxies=None to bypass local proxy errors (WinError 10061)
        response = requests.post(url, headers=headers, data=data, verify=False, timeout=5, proxies={"http": None, "https": None})
        response.raise_for_status()
        
        result_json = response.json()
        
        available_slots = []
        if result_json.get("status"):
            # DEBUG: Print the first item to see what it looks like
            if result_json.get("data"):
                print(f"[DEBUG] Raw Item 0: {result_json.get('data')[0]}")
            
            for item in result_json.get("data", []):
                # Check for availability. 
                # DEBUG: Print items that have ANY 'Y' or different status
                # If sale_ck is 'Y', it's definitely open.
                # Sometimes 'sale_ck' is 'N' but 'enable' is 'Y'? or 'sale_doc' changes?
                
                # Check ALL items for now to find the pattern
                # print(f"[DEBUG] {item['hh']}:{item['mm']} -> sale_ck={item.get('sale_ck')}, enable={item.get('enable')}")

                if item.get("sale_ck") == "Y" or item.get("enable") == "Y":
                    slot_info = f"{item['hh']}:{item['mm']} (Theme: {item['theme_num']})"
                    available_slots.append(slot_info)
        
        return available_slots

    except Exception as e:
        print(f"Error checking availability: {e}")
        return []

if __name__ == "__main__":
    # Test with the values provided by user
    print("Testing checker with 2026-01-09...")
    slots = check_availability("2026-01-09", "67", "22")
    print(f"Available slots: {slots}")
