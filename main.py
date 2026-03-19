import os
import re

technologies = ["React", "Python", "JavaScript", "SQL", "Go", "CSS"]

directory = os.listdir('..')

project_tech = []

for repos in directory:
    try:
        repo_path = os.path.join("..", repos)
        repo_files = os.listdir(repo_path)
        for file in repo_files:
            if file.lower().startswith("readme"):
                file_path = os.path.join(repo_path, file)
                with open(file_path, 'r', encoding='utf-8') as readme_file:
                    content = readme_file.read()
                    for tech in technologies:
                        if re.search(r'\b' + tech + r'\b', content):
                            project_tech.append(tech)
                    break
    except NotADirectoryError as e:
        print(f"Error: {repo_path} is not a directory. Skipping. Details: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

print("Found technologies: ", project_tech)


