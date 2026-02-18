from pyscript import document

# Global Image Assets
TEAMS = {
    "Yellow Tigers": "https://lh7-rt.googleusercontent.com/docsz/AD_4nXdI0SCrx93LCnJR8Nwd_BUgISDhvkkfm-BT-3I8n0FEHdiPW2VB7rUGwJWQgCD0x2qaKn5CX9Z_Icf-F7fKzXWLrmaN6J3p7f6lr8IFki7Gwrj7YiVCGDv4-ZQPZdFrwzvtZ7SDir5o8uBMnkUTfjw?key=ZleEhdKJAAHCBHL55WGzYw",
    "Blue Bears": "https://lh7-rt.googleusercontent.com/docsz/AD_4nXesq1NaV9kV06LBOyOXpL_GWwt9iHbAXnCK7OIYJpgsPxJVaAS3Gq4C37HHo0JecwfMVQ0iIPDdYrpy3AoVkV94uEDJfO2gQC7FxnqS8uq_82J7te-iCdPx0lkjCEGpySaBg6B9ojbTJJK0vlV4mQ?key=ZleEhdKJAAHCBHL55WGzYw",
    "Red Bulldogs": "https://lh7-rt.googleusercontent.com/docsz/AD_4nXcaXqWjUGLrrzi0ARgE-1yDeZxShxocLA3KRpQ0yLr9dlxWDlNQtZHAhrmqJ3sVkgNYONGcGrz6iPZqkXzRCI1rbOrD58ucbBqTH-D-wuObksqvITnJ9jP0I71yKlcEP0uFBS7sAuZRrMx5Td44pBM?key=ZleEhdKJAAHCBHL55WGzYw",
    "Green Hornets": "https://lh7-rt.googleusercontent.com/docsz/AD_4nXcUMgblQF0EfXIgNSCxhpnbCAqMjsu6Mk0BaPYidMIHqWkTkRbKtueo0Ed4a9aW62mgkodL0cMfE9RQZ7bTOLIQ-fpZx9TAWabR3EaZeDaRgrc3LRhpJyETAZtT5T7gqlKDPl-dJLV9331eFCMDrwQ?key=ZleEhdKJAAHCBHL55WGzYw"
}

# Unique mapping: Each section gets 1 of the 4 teams per grade.
# No section has the same team in the same grade level.
ASSIGNMENTS = {
    "7-Emerald": "Blue Bears", "7-Ruby": "Red Bulldogs", "7-Topaz": "Yellow Tigers", "7-Sapphire": "Green Hornets",
    "8-Emerald": "Red Bulldogs", "8-Ruby": "Yellow Tigers", "8-Topaz": "Green Hornets", "8-Sapphire": "Blue Bears",
    "9-Emerald": "Yellow Tigers", "9-Ruby": "Green Hornets", "9-Topaz": "Blue Bears", "9-Sapphire": "Red Bulldogs",
    "10-Emerald": "Green Hornets", "10-Ruby": "Blue Bears", "10-Topaz": "Red Bulldogs", "10-Sapphire": "Yellow Tigers"
}

def check_status(event):
    is_reg = document.querySelector("#reg_yes").checked
    is_med = document.querySelector("#med_yes").checked
    grade = document.querySelector("#grade").value
    section = document.querySelector("#section").value
    
    msg = document.querySelector("#status-msg")
    pic = document.querySelector("#team-img")
    
    # Standard reset
    pic.style.display = "none"
    msg.style.color = "white"

    # --- CONDITIONAL ELIGIBILITY CHECK ---
    if not is_reg:
        msg.innerText = "INSTRUCTION: Please register online first."
        msg.style.color = "#ff4d4d"
    elif not is_med:
        msg.innerText = "INSTRUCTION: Please secure a medical clearance."
        msg.style.color = "#ff4d4d"
    elif grade == "" or section == "":
        msg.innerText = "INSTRUCTION: Please select your Grade and Section."
        msg.style.color = "#ff4d4d"
    else:
        # Success Logic
        key = f"{grade}-{section}"
        team = ASSIGNMENTS.get(key)
        
        msg.innerHTML = f"<span style='color: #FFD700;'>CONGRATULATIONS!</span><br>You are assigned to the {team}."
        pic.src = TEAMS[team]
        pic.style.display = "block"

# Requirement: Proper indentation and clear use of conditional statements.