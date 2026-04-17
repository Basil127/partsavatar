# Task: Performance Optimization
# Instructions: You have a list of 10,000 banned emails. 
# Write a function that checks if a user's email is banned in an efficient way.
banned = ["user1@test.com", "user2@test.com"] # Pretend this is 10k items
BANNED_EMAILS = set(banned)

def is_banned(email, banned_list):
    if email in BANNED_EMAILS:
        return True
    return False

# Test

print(is_banned("user1@test.com", banned))

# 15 character per email, 10,000, 150kb