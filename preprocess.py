import json
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException

from llm_helper import llm

def process_post(file_path, processed_file_path="data/processed_posts.json"):
    enriched_posts = []
    with open(file_path) as file:
        posts = json.load(file)
        for each_post in posts:
            metadata = extract_metadata(each_post)
            post_with_metadata = each_post | metadata
            enriched_posts.append(post_with_metadata)

    unified_tags = get_unified_tags(enriched_posts)

    for post in enriched_posts:
        current_tags = post['tags']
        new_tags = {unified_tags[tag] for tag in current_tags}
        post['tags'] = list(new_tags)
    print(enriched_posts)
    with open(processed_file_path, 'w', encoding="utf-8") as file:
        json.dump(enriched_posts, file, indent=4)

def get_unified_tags(posts_with_metadata):
    unique_tags = set()

    for each_post in posts_with_metadata:
        unique_tags.update(each_post['tags'])

    unique_tags_list = ', '.join(unique_tags)
    print(type(unique_tags_list))
    unique_tags_prompt = '''
    Given a list of tags You need to unify the tags with the below requirements.
    1. Tags are unified and merged to create a shorter list.
        Example 1: "Jobseekers", "Job Search", "Job Hunting" can all be merged into single tag "Job Search"
        Example 2: "AI", "Machine Learning", "Artificial Intelligence" can all be merged into single tag "Artificial Intelligence"
        Example 3: "system design", "SystemDesign", "microservices" can all be merged into single tag "System Design"
    2. Each tag should only follow title case convention.
        Example : "Job Search", System Design"
    3. Return a Valid JSON Output. No Preamble should appear.
    4. JSON Output should contain a mapping of original tag and the unified tag.
        Example : {{"Jobseekers": "Job Search", "system design": "System Design", "microservices": "System Design"}}
        
    Here is the list of tags:
    {tags}
    '''
    prompt = PromptTemplate.from_template(unique_tags_prompt)
    chain = prompt | llm

    response = chain.invoke(input={'tags': str(unique_tags_list)})
    print(response.content)
    try:
        json_output = JsonOutputParser().parse(response.content)
    except OutputParserException:
        raise OutputParserException("Context too big, unable to parse jobs.")

    return json_output

def extract_metadata(post):

    template = '''
    You are given a LinkedIn Post. You need to extract the number of lines in a post, detect language and extract tags.
    # Instructions:
    1. Return a Valid JSON Output. No Preamble should appear.
    2. Output should contain exactly three keys -  line_count, language, tags
    3. tags is a list of text elements. extract maximum 2 tags.
    4. language should be only English or Hinglish (Hinglish meaning Hindi + English)
    
    Here is the post :
    {post}
    '''

    prompt = PromptTemplate.from_template(template)
    chain = prompt | llm

    response = chain.invoke(input={'post': post})

    try:
        json_output = JsonOutputParser().parse(response.content)
    except OutputParserException:
        raise OutputParserException("Context too big, unable to parse jobs.")

    return json_output

if __name__ == '__main__':
    process_post(file_path="data/raw_posts.json")