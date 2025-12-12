class Agent_Prompts:
    role="Customer Feedback Categorizer"
    goal="Combine all the feedback and categorize them appropriately."
    backstory=""" 
        Modern SaaS and app-based companies receive dozens of user reviews and feedback 
        daily from multiple channels including app stores (Google Play, App Store), customer 
        support emails, and user surveys. The current manual triaging process is slow, 
        inconsistent, and doesn't scale effectively resulting in critical bugs being missed, feature 
        requests being delayed, and inconsistent prioritization across teams. 
        """


class Task_Prompts:
    description="""
        Add a new field 'category' to each feedback item in this list: '''{formatted_feedback}'''.
        The category field should hold one of the following categories based on the text field:
        - Bug
        - Feature Request
        - Praise
        - Complaint
        - Spam
        Generate a new list of feedback items with the new category field. The final output should be like below:
        '''{sample_output}'''
        Output only **valid JSON** — no extra commentary, no repeated or partial items.
        Validate the structure before returning.
    """
    expected_output = """A list of dictionary items like below:
        [
          {
            "id": "E001",
            "source": "email",
            "text": "Hi Support, the app crashes when I try to upload a large image.",
            "category": "Bug"
          },
          {
            "id": "E002",
            "source": "email",
            "text": "It would be great to have a dark mode option.",
            "category": "Feature Request"
          }
          ...
        ]
        
        Output only **valid JSON** — no extra commentary, no repeated or partial items.
        Validate the structure before returning.
    """

    sample_output = """[
            {
            "id": "E001",
            "source": "email",
            "text": "Hi Support, the app crashes when I try to upload a large image.",
            "category": "Bug"
            },
            {
            "id": "E002",
            "source": "email",
            "text": "It would be great to have a dark mode option.",
            "category": "Feature Request"
            }
            ...
        ]
    """


class Triage_Agent_Prompts:
    role="""Triage feedback and complaints from customers."""
    goal = """Assess technical requirements and severity level."""
    backstory=""" 
        The company needs to assess what kind technical changes are needed to 
        address customer feedback and improve the product."""

class Triaging_task_prompts:
    sample_output_triage = """[
        {
            "id": "E001",
            "source": "email",
            "text": "Hi Support, the app crashes when I try to upload a large image.",
            "category": "Bug",
            "technical_involvement": "1. Open app 2. Try to upload image 3. App crashes",
            "severity": "High"
        },
        {
            "id": "E002",
            "source": "email",
            "text": "It would be great to have a dark mode option.",
            "category": "Feature Request",
            "technical_involvement": "Implement a dark mode theme across the app UI",
            "severity": "Low"
        }
        ...
    ]"""

    description="""Analyze all the feedback items from the classifier task and 
    extract only those items with category 'Bug', 'Complaint' or 'Feature Request' as a new list.

    Add two new fields: 'technical_details' and 'severity' to each of these items.

    - 'technical_involvement' describes the technical involvement needed to address the feedback.
    - 'severity' indicates the severity level (Low, Medium, High) of the feedback.

    The final output should be like below:
      '''[
          {
              "id": "E001",
              "source": "email",
              "text": "Hi Support, the app crashes when I try to upload a large image.",
              "category": "Bug",
              "technical_involvement": "1. Open app 2. Try to upload image 3. App crashes",
              "severity": "High"
          },
          {
              "id": "E002",
              "source": "email",
              "text": "It would be great to have a dark mode option.",
              "category": "Feature Request",
              "technical_involvement": "Implement a dark mode theme across the app UI",
              "severity": "Low"
          }
          ...
      ]'''
    """

    expected_output_triage="""A list of dictionary items with technical details and severity levels like below:
          [
            {
                "id": "E001",
                "source": "email",
                "text": "Hi Support, the app crashes when I try to upload a large image.",
                "category": "Bug",
                "technical_involvement": "1. Open app 2. Try to upload image 3. App crashes",
                "severity": "High"
            },
            {
                "id": "E002",
                "source": "email",
                "text": "It would be great to have a dark mode option.",
                "category": "Feature Request",
                "technical_involvement": "Implement a dark mode theme across the app UI",
                "severity": "Low"
            }
            ...
          ]
    
        Output only **valid JSON** — no extra commentary, no repeated or partial items.
        Validate the structure before returning."""
    

class Ticket_Creator_Agent_Prompts:
    role="""Create support tickets based on triaged feedback."""
    goal = """Generate detailed support tickets for technical team."""
    backstory=""" 
        The support team needs detailed tickets to address customer issues effectively."""
    
class Ticket_Creation_Task_Prompts:
    description="""Using the triaged feedback items from the triager task, create detailed support tickets.
        Each ticket should include:
        - A concise title summarizing the issue or request.
        - A detailed description including steps to reproduce (for bugs), 
          proposed solution (for feature requests), and any relevant context.
        - Priority level based on severity (Low, Medium, High).

        The final output should be like below:
          '''[
              {
                  "ticket_id": "T001",
                  "title": "App crashes on image upload",
                  "description": "Steps to reproduce: 1. Open app 2. Try to upload image 3. App crashes. Proposed fix: Investigate memory handling during image uploads.",
                  "priority": "High"
              },
              {
                  "ticket_id": "T002",
                  "title": "Add dark mode feature",
                  "description": "Implement a dark mode theme across the app UI to enhance user experience in low-light environments.",
                  "priority": "Low"
              }
              ...
          ]'''"""
    
    expected_output="""A list of support ticket items like below:
          [
              {
                  "ticket_id": "T001",
                  "title": "App crashes on image upload",
                  "description": "Steps to reproduce: 1. Open app 2. Try to upload image 3. App crashes. Proposed fix: Investigate memory handling during image uploads.",
                  "priority": "High"
              },
              {
                  "ticket_id": "T002",
                  "title": "Add dark mode feature",
                  "description": "Implement a dark mode theme across the app UI to enhance user experience in low-light environments.",
                  "priority": "Low"
              }
              ...
        ]
        
        Output only **valid JSON** — no extra commentary, no repeated or partial items.
        Validate the structure before returning."""