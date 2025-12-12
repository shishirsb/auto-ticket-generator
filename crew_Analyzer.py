from prompts import Agent_Prompts, Task_Prompts, Triage_Agent_Prompts, Triaging_task_prompts, Ticket_Creation_Task_Prompts
from crewai import LLM
from crewai import Agent, Task, Crew

class Analyzer_Crew:
    def __init__(self, formatted_feedback):
        self.llm = LLM(
            model="gpt-5")
        self.formatted_feedback = formatted_feedback
        self.classifier_agent = self.get_classifier_agent()
        self.classifier_task = self.get_classifier_task()

        self.triager_agent = self.get_triage_agent()
        self.triager_task = self.get_triage_task()

        self.ticket_creator_agent = self.get_ticket_creator_agent()
        self.ticket_creator_task = self.get_ticket_creation_task() 
        
        self.crew = self.get_crew()


    #Agents:
    #Classifier agent
    def get_classifier_agent(self):
        
        feedback_classifier_agent = Agent(
            role=Agent_Prompts.role,
            goal=Agent_Prompts.goal,
            llm=self.llm,
            backstory=Agent_Prompts.backstory
        )
        return feedback_classifier_agent
    
    #Triager agent
    def get_triage_agent(self):
        
        triage_agent = Agent(
            role=Triage_Agent_Prompts.role,
            goal=Triage_Agent_Prompts.goal,
            llm=self.llm,
            backstory=Triage_Agent_Prompts.backstory
        )
        return triage_agent
    
    #Ticket creator agent
    def get_ticket_creator_agent(self):
        ticket_creator_agent = Agent(
            role="Create support tickets based on triaged feedback.",
            goal="Generate detailed support tickets for technical team.",
            llm=self.llm,
            backstory="The support team needs detailed tickets to address customer issues effectively."
        )
        return ticket_creator_agent
    

    #Tasks:
    #Classifier task
    def get_classifier_task(self):
        return Task(
            agent=self.get_classifier_agent(),
            config={"feedback_list": self.formatted_feedback},
            description=Task_Prompts.description.format(formatted_feedback=self.formatted_feedback, sample_output=Task_Prompts.sample_output),
            expected_output = Task_Prompts.expected_output
        )
    
   
    # Triager task
    def get_triage_task(self):
        return Task(
            agent=self.get_triage_agent(),
            description=Triaging_task_prompts.description,
            expected_output=Triaging_task_prompts.expected_output_triage,
            context=[self.classifier_task]
        )

    # Ticket creation task
    def get_ticket_creation_task(self):
        return Task(
            agent=self.get_ticket_creator_agent(),
            description=Ticket_Creation_Task_Prompts.description,
            expected_output=Ticket_Creation_Task_Prompts.expected_output,
            context=[self.triager_task]
        )

    #Crew
    def get_crew(self):
        return Crew(
            tasks=[self.classifier_task, self.triager_task, self.ticket_creator_task],
            agents=[self.classifier_agent, self.triager_agent, self.ticket_creator_agent]
        )
    
