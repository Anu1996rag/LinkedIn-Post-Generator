from llm_helper import llm
from few_shot import FewShotPosts

fs = FewShotPosts()

def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"
    elif length == "Medium":
        return "5 to 10 lines"
    elif length == "Long":
        return "more than 10 lines"

def get_prompt(topic, length, language):
    prompt = f"""
    Generate a LinkedIn Post using below given information.No Preamble should be added.
    1. Topic - {topic}
    2. Length - {get_length_str(length)}
    3. Language - {language}
    
    Generate only one post always.
    If the language is Hinglish , it means that it is a mix of Hindi and English.
    The generated content or script should strictly be in English.
    
    """
    examples = fs.get_filtered_posts(length, language, topic)

    if examples:
        prompt += "\n4. Generate post in a style based on examples given below.\n"
        for index, example in enumerate(examples):
            post_text = example["text"]
            prompt += f"\n\nExample {index + 1}:\n{post_text}\n"

            # take at most 2 examples
            if index == 1:
                break

    return prompt

def generate_posts(topic, length, language):
    prompt = get_prompt(topic, length, language)
    response = llm.invoke(prompt)
    return response.content

if __name__ == '__main__':
    post = generate_posts("System Design", "Short", "English")
    print(post)