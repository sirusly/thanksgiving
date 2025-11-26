import json
import os

# Thanksgiving Project! 
# 感恩节项目！
# Thanksgiving is about being thankful for what we have.
# 感恩节是关于感恩我们拥有的一切。

print("=" * 60)
print("Thanksgiving Project! 感恩节项目!")
print("Thanksgiving is about being thankful for what we have.")
print("感恩节是关于感恩我们拥有的一切。")
print("=" * 60)

print("\nThis project demonstrates:")
print("• print() statements - Used to display menus, user entries, and formatted output")
print("• input() for user interaction - Gets names, gratitude items, menu choices, and passwords")
print("• if-elif-else statements - Controls menu navigation, password verification, and search logic")
print("• Lists - Stores examples of gratitude and search results")
print("• Dictionaries - Main data structure storing all student entries with nested information")
print("• String formatting and manipulation - Creates borders, formats output, and handles bilingual text")

# File to save our data
DATA_FILE = "thankful_wall_data.json"

# Dictionary to store our thankful wall entries
# Structure: {student_id: {"english_name": "", "chinese_name": "", "thankful_for": ""}}
thankful_wall = {}

# List of examples for what to be thankful for
thankful_examples = [
    "family and friends 家人和朋友",
    "good health 健康",
    "education opportunities 教育机会",
    "delicious food 美味的食物",
    "warm home 温暖的家",
    "kind teachers 善良的老师",
    "beautiful nature 美丽的大自然",
    "technology 科技",
    "music and art 音乐和艺术",
    "peaceful life 和平的生活"
]


def load_data():
    """Load thankful wall data from file"""
    global thankful_wall
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r', encoding='utf-8') as file:
                thankful_wall = json.load(file)
            print("Previous entries loaded successfully! 之前的条目已成功加载!")
        else:
            print("Starting with empty thankful wall. 从空的感恩墙开始。")
            thankful_wall = {}
    except Exception as e:
        print(f"Error loading data: {e}")
        thankful_wall = {}


def save_data():
    """Save thankful wall data to file"""
    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(thankful_wall, file, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False


def display_thankful_wall():
    """Display all entries on the thankful wall"""
    print("\n" + "*" * 20)
    print("        THANKFUL WALL 感恩墙")
    print("*" * 20)

    if not thankful_wall:
        print("\nThe wall is empty... Let's add some gratitude! 墙上空空的... 让我们添加一些感恩!")
        return

    for student_id, info in thankful_wall.items():
        print(f"\nStudent {student_id}:")
        print(f"   English Name: {info['english_name']}")
        print(f"   Chinese Name: {info['chinese_name']}")
        print(f"   Thankful For: {info['thankful_for']}")
        print("-" * 40)


def add_to_thankful_wall():
    """Add a new entry to the thankful wall"""
    print("\n" + "=" * 50)
    print("Let's add to our Thankful Wall! 让我们添加到感恩墙!")
    print("=" * 50)

    # Get student information
    english_name = input("\nEnter your English name: ").strip()
    chinese_name = input("Enter your Chinese name 输入中文名字: ").strip()

    if not english_name or not chinese_name:
        print("Please enter both names! 请输入两个名字!")
        return

    # Show examples of what to be thankful for
    print("\nHere are some examples of what you might be thankful for:")
    print("以下是一些你可能感恩的事情的例子:")
    for i, example in enumerate(thankful_examples, 1):
        print(f"{i}. {example}")

    # Get what they're thankful for
    thankful_item = input("\nWhat are you thankful for? 你感恩什么? ")

    if not thankful_item:
        print("Please enter something you're thankful for! 请输入你感恩的事情!")
        return

    # Generate a student ID (find the next available number)
    if thankful_wall:
        student_id = str(max(int(id) for id in thankful_wall.keys()) + 1)
    else:
        student_id = "1"

    # Add to our dictionary
    thankful_wall[student_id] = {
        "english_name": english_name,
        "chinese_name": chinese_name,
        "thankful_for": thankful_item
    }

    # Save to file
    if save_data():
        print(f"\nThank you {english_name} ({chinese_name})!")
        print(f"Your gratitude has been added to the wall! 你的感恩已添加到墙上!")
        print(f"You are thankful for: {thankful_item}")
    else:
        print("There was an error saving your entry. Please try again.")


def search_thankful_wall():
    """Search for specific entries on the wall"""
    print("\nSearch Thankful Wall 搜索感恩墙")

    if not thankful_wall:
        print("The wall is empty! 墙上空空的!")
        return

    search_term = input("Enter name or keyword to search for: ").lower()

    found_entries = []
    for student_id, info in thankful_wall.items():
        if (search_term in info['english_name'].lower() or
                search_term in info['chinese_name'] or
                search_term in info['thankful_for'].lower()):
            found_entries.append((student_id, info))

    if found_entries:
        print(f"\nFound {len(found_entries)} matching entries: 找到{len(found_entries)}个匹配项:")
        for student_id, info in found_entries:
            print(f"\nStudent {student_id}: {info['english_name']} ({info['chinese_name']})")
            print(f"Thankful for: {info['thankful_for']}")
    else:
        print("No matching entries found. 没有找到匹配项。")


def display_statistics():
    """Display statistics about the thankful wall"""
    print("\nThankful Wall Statistics 感恩墙统计")
    print(f"Total entries: {len(thankful_wall)} 总条目数")

    if thankful_wall:
        # Count how many times common words appear
        common_words = {
            "family": 0,
            "friend": 0,
            "health": 0,
            "food": 0,
            "school": 0,
            "teacher": 0,
            "home": 0,
            "love": 0
        }

        for info in thankful_wall.values():
            thankful_text = info['thankful_for'].lower()
            for word in common_words:
                if word in thankful_text:
                    common_words[word] += 1

        print("\nCommon themes 常见主题:")
        for word, count in common_words.items():
            if count > 0:
                print(f"{word.title()}: {count} times")


def admin_section():
    """Admin section for managing entries"""
    print("\nADMIN SECTION 管理员部分")

    # Password check
    password = input("Enter admin password: ")
    if password != "admin":
        print("Incorrect password! 密码错误!")
        return

    print("\nAccess granted! 访问批准!")

    while True:
        print("\n" + "=" * 40)
        print("     ADMIN MENU 管理员菜单")
        print("=" * 40)
        print("1. View all entries 查看所有条目")
        print("2. Delete an entry 删除条目")
        print("3. Delete all entries 删除所有条目")
        print("4. Back to main menu 返回主菜单")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            display_thankful_wall()

        elif choice == "2":
            if not thankful_wall:
                print("No entries to delete. 没有可删除的条目。")
                continue

            display_thankful_wall()
            entry_id = input("\nEnter the Student ID to delete: ")

            if entry_id in thankful_wall:
                entry = thankful_wall[entry_id]
                print(f"\nEntry to delete:")
                print(f"Student {entry_id}: {entry['english_name']} ({entry['chinese_name']})")
                print(f"Thankful for: {entry['thankful_for']}")

                confirm = input("\nAre you sure you want to delete this entry? (y/n): ").lower()
                if confirm == 'y':
                    del thankful_wall[entry_id]
                    if save_data():
                        print("Entry deleted successfully! 条目删除成功!")
                    else:
                        print("Error saving changes.")
                else:
                    print("Deletion cancelled. 删除已取消。")
            else:
                print("Invalid Student ID! 无效的学生ID!")

        elif choice == "3":
            if not thankful_wall:
                print("No entries to delete. 没有可删除的条目。")
                continue

            confirm = input("Are you sure you want to delete ALL entries? (y/n): ").lower()
            if confirm == 'y':
                thankful_wall.clear()
                if save_data():
                    print("All entries deleted! 所有条目已删除!")
                else:
                    print("Error saving changes.")
            else:
                print("Deletion cancelled. 删除已取消。")

        elif choice == "4":
            print("Returning to main menu... 返回主菜单...")
            break

        else:
            print("Invalid choice! 无效选择!")


def main_menu():
    """Display the main menu and handle user choices"""
    while True:
        print("\n" + "=" * 50)
        print("          MAIN MENU 主菜单")
        print("=" * 50)
        print("1. View Thankful Wall 查看感恩墙")
        print("2. Add to Thankful Wall 添加到感恩墙")
        print("3. Search Thankful Wall 搜索感恩墙")
        print("4. View Statistics 查看统计")
        print("5. Admin Section 管理员部分")
        print("6. Exit 退出")
        print("=" * 50)

        choice = input("\nEnter your choice (1-6): ")

        if choice == "1":
            display_thankful_wall()
        elif choice == "2":
            add_to_thankful_wall()
        elif choice == "3":
            search_thankful_wall()
        elif choice == "4":
            display_statistics()
        elif choice == "5":
            admin_section()
        elif choice == "6":
            print("\nThank you for using the Thankful Wall! 感谢使用感恩墙!")
            print("Happy Thanksgiving! 感恩节快乐!")
            break
        else:
            print("Invalid choice! Please enter 1-6. 无效选择! 请输入1-6。")


# Add some sample entries if the wall is empty
def add_sample_entries():
    """Add some sample entries if the wall is empty"""
    if not thankful_wall:
        sample_entries = {
            "1": {"english_name": "John", "chinese_name": "张三",
                  "thankful_for": "my family and good health 我的家人和健康"},
            "2": {"english_name": "Emily", "chinese_name": "李四",
                  "thankful_for": "delicious food and warm home 美味的食物和温暖的家"},
            "3": {"english_name": "Mike", "chinese_name": "王五", "thankful_for": "education opportunities 教育机会"}
        }
        thankful_wall.update(sample_entries)
        save_data()
        print("Sample entries added to demonstrate the wall. 已添加示例条目来演示墙。")


# Start the program
print("\nInitializing Thankful Wall... 初始化感恩墙...")
load_data()

# Ask if user wants to add sample entries if wall is empty
if not thankful_wall:
    add_sample = input("\nWould you like to add sample entries to start? (y/n): ").lower()
    if add_sample == 'y':
        add_sample_entries()

# Start the main menu
main_menu()