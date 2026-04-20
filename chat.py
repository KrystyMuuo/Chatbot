import pandas as pd

# Load our health data
df = pd.read_csv('mzizi.csv')

print("Leo: Habari! I'm your Mzizi Eats assistant. Ask me about our fresh produce, delivery, or payments.")

while True:
    # 1. Get the user's input
    user_text = input("\nYou: ").lower()

    # 2. Check if they want to exit
    if user_text == "quit":
        print("Leo: Kwaheri! Hope to see your order soon.")
        break

    # 3. The "Librarian" Loop
    found_answer = False
    
    for index, row in df.iterrows():
        # Clean up the keywords from the CSV row
        keywords_list = str(row['Keywords']).split(',')
        
        # Check every keyword in that row
        for word in keywords_list:
            clean_word = word.strip().lower()
            
            # If the keyword is inside the user's sentence
            if clean_word in user_text:
                print("Leo:", row['Response'])
                found_answer = True
                break # Stop looking at keywords for this row
        
        if found_answer:
            break # Stop looking at other rows since we found a match

    # 4. If we went through the whole CSV and found nothing
    if not found_answer:
        print("Leo: I'm not sure about that. Try asking about 'M-Pesa', 'delivery to Westlands', or 'fresh tomatoes'.")