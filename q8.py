prompt_a = """
I am a marketing manager at a retail company and we have just finished 
a three-month campaign. My team has collected customer feedback through 
an online survey and we now have about 500 responses stored in a 
spreadsheet. Each response includes the customer's age group, the 
product they purchased, their satisfaction rating from 1 to 5, and a 
short written comment. I need to present the findings to our CEO next 
Friday in a way that is easy to understand. Can you analyse this data 
for me, highlight which age groups and products have the lowest 
satisfaction scores, identify the most common complaints from the 
written comments, and summarise everything in a short paragraph I can 
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1
# Read both prompts above carefully, then answer the questions below as comments.

# Q8a: Which prompt do you think will get a better response from an AI?
# Your answer:
# Prompt B will likely get a better response from an AI.

# Q8b: Give TWO reasons to support your choice.
# Your answer (Reason 1):
# Prompt B is more structured because it clearly separates the role, task, data,
# steps, audience, and constraints. This helps the AI understand exactly what to do.

# Your answer (Reason 2):
# Prompt B gives a clear step-by-step process, so the AI is less likely to miss
# important parts such as identifying low satisfaction scores, finding complaint
# themes, and writing the executive summary.

# Q8c: What is ONE strength of the prompt you did NOT choose?
# Your answer:
# Prompt A sounds more natural and gives useful business context, such as the
# campaign being completed and the need to present findings to the CEO next Friday.


# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
# Your answer:
# I will rewrite Prompt B by borrowing the natural business context from Prompt A.
# This makes Prompt B stronger because it keeps the clear structure while adding
# more background about why the analysis is needed.

# Rewritten prompt:
# Role: You are a data analyst helping a retail marketing team.
# Context: We have just completed a three-month campaign and collected about
# 500 customer survey responses in a spreadsheet. I need to present the findings
# to our CEO next Friday in a way that is easy to understand.
# Task: Analyse the survey data.
# Data: Each response includes age group, product purchased, satisfaction rating
# from 1 to 5, and a short written comment.
# Steps:
# 1. Identify the age groups with the lowest satisfaction scores.
# 2. Identify the products with the lowest satisfaction scores.
# 3. Extract the most common complaint themes from the written comments.
# 4. Summarise the key findings in one concise executive summary paragraph.
# Audience: CEO.
# Constraints: Keep the summary concise and free of technical jargon.
