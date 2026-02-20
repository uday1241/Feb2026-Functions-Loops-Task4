def verify_mobile_recharge():
    allowed_packages = [199, 299, 399, 599]
    minimum_amt = 50
    
    while True:
        try:
            user_input = int(input("Please enter recharge amount: "))
            
            if user_input < minimum_amt:
                print(f"Amount should be minimum ₹{minimum_amt}")
                continue
            
            if user_input not in allowed_packages:
                print(f"Invalid! Choose from: {allowed_packages}")
                choice = input("Want to try again? (yes/no): ").strip().lower()
                if choice != 'yes':
                    print("Transaction cancelled")
                    break
            else:
                print(f"Success! ₹{user_input} recharged")
                break
        except ValueError:
            print("Invalid input")
            choice = input("Want to try again? (yes/no): ").strip().lower()
            if choice != 'yes':
                break

def analyze_stock_levels(products_dict):
    threshold_value = 15
    for item_name, qty in products_dict.items():
        if qty < threshold_value:
            print(f"{item_name}: Reorder Alert")
        else:
            print(f"{item_name}: Stock OK")

products_dict = {'Laptop': 10, 'Mouse': 20, 'Keyboard': 14, 'Monitor': 25, 'USB Cable': 5}
analyze_stock_levels(products_dict)

def evaluate_student_performance(score_list):
    sum_of_scores = 0
    for score in score_list:
        sum_of_scores += score
    avg_score = sum_of_scores / len(score_list)
    
    if avg_score >= 50:
        final_result = "Pass"
    else:
        final_result = "Fail"
    
    print(f"Average: {avg_score:.2f}")
    print(f"Result: {final_result}")
    return final_result

score_list = [65, 70, 55, 80, 60]
evaluate_student_performance(score_list)

def compute_taxi_cost():
    starting_charge = 50
    rate_per_kilometer = 12
    surge_multiplier = 0.25
    
    while True:
        try:
            trip_distance = float(input("Enter trip distance (km): "))
            peak_time = input("Is it peak time? (yes/no): ").strip().lower()
            
            total_cost = starting_charge + (trip_distance * rate_per_kilometer)
            
            if peak_time == 'yes':
                total_cost = total_cost + (total_cost * surge_multiplier)
                print("Peak hour charge added (25%)")
            
            print(f"Total Cost: ₹{total_cost:.2f}")
            
            again = input("Calculate again? (yes/no): ").strip().lower()
            if again != 'yes':
                print("Thank you")
                break
        except ValueError:
            print("Please enter valid number")
            again = input("Try again? (yes/no): ").strip().lower()
            if again != 'yes':
                break

def verify_attendance_eligibility(daily_record):
    days_present = 0
    
    for day_status in daily_record:
        if day_status == 'P':
            days_present += 1
    
    total_working_days = len(daily_record)
    attendance_rate = (days_present / total_working_days) * 100
    
    print(f"Total Days: {total_working_days}")
    print(f"Present: {days_present}")
    print(f"Attendance: {attendance_rate:.2f}%")
    
    if attendance_rate >= 75:
        print("Status: Eligible")
        return "Eligible"
    else:
        print("Status: Not Eligible")
        return "Not Eligible"

daily_record = ['P', 'P', 'A', 'P', 'P', 'P', 'A', 'P', 'P', 'P']
verify_attendance_eligibility(daily_record)

def assess_password_security(pwd):
    min_length = 8
    
    if len(pwd) < min_length:
        print("Too short! Need minimum 8 characters")
        return "Weak"
    
    contains_number = False
    contains_special_char = False
    valid_special = "@#$"
    
    for character in pwd:
        if character.isdigit():
            contains_number = True
        if character in valid_special:
            contains_special_char = True
    
    if contains_number and contains_special_char:
        print("Strong password!")
        return "Strong"
    else:
        issues = []
        if not contains_number:
            issues.append("number")
        if not contains_special_char:
            issues.append("special char (@#$)")
        print(f"Weak! Missing: {', '.join(issues)}")
        return "Weak"

test_pwds = ["pass", "password123", "Pass@123", "secure#99"]
for pwd in test_pwds:
    print(f"\nTesting: {pwd}")
    assess_password_security(pwd)
