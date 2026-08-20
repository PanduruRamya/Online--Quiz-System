import mysql.connector

def run_quiz():
    try:
        # MySQL Database Connection
        db = mysql.connector.connect(
            host="localhost",
            user="root",                # Your MySQL username
            password="YOUR_MYSQL_PASSWORD", # Enter your MySQL password here
            database="quiz_db"
        )
        cursor = db.cursor()

        # Fetch questions from Database
        cursor.execute("SELECT * FROM questions")
        questions = cursor.fetchall()

        score = 0
        total_questions = len(questions)

        print("\n==========================================")
        print("    ONLINE QUIZ SYSTEM (Python & MySQL)   ")
        print("==========================================\n")

        for q in questions:
            # q[0]=id, q[1]=question, q[2..5]=options, q[6]=correct_option
            print(f"Q: {q[1]}")
            print(f"1. {q[2]}")
            print(f"2. {q[3]}")
            print(f"3. {q[4]}")
            print(f"4. {q[5]}")

            try:
                user_answer = int(input("\nYour Answer (Select 1, 2, 3, or 4): "))
                if user_answer == q[6]:
                    print("✅ Correct Answer!\n")
                    score += 1
                else:
                    print(f"❌ Wrong! Correct Answer: {q[6]}\n")
            except ValueError:
                print("❌ Invalid Input! Please enter a number between 1 and 4.\n")

            print("-" * 40)

        # Results
        print("\n==========================================")
        print(f" Quiz Completed! Your Score: {score} / {total_questions}")
        print("==========================================\n")

    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
    finally:
        if 'db' in locals() and db.is_connected():
            cursor.close()
            db.close()

if __name__ == "__main__":
    run_quiz()