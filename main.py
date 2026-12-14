
import asyncio ## Python-la asynchronous tasks-ah efficiently execute panna use panra built-in module.

from autogen_agentchat.agents import AssistantAgent ## AutoGen library-la irundhu AssistantAgent class-ah import panni, AI agents create panna use panrom.
from autogen_agentchat.teams import RoundRobinGroupChat ## AutoGen-la RoundRobinGroupChat class-ah import panni, multiple AI agents-ah turn-by-turn execute panna use panrom.
from autogen_agentchat.conditions import ( ## AutoGen-la agents eppo stop aaganum-nu decide panra termination conditions-ah import panna use panrom.
    TextMentionTermination, ## Agent response-la specific word (e.g., APPROVED) vandha team execution-ah stop panna use panrom.
    MaxMessageTermination ## Maximum number of messages reach aana team execution-ah stop panna use panrom.
)
from autogen_ext.models.openai import OpenAIChatCompletionClient ## AutoGen-la OpenAI-compatible LLM models (namma project-la Groq) connect panni AI agents-ku model access provide panna use panrom.


# =====================================
# 1. GROQ API CONFIGURATION
# =====================================

model_client = OpenAIChatCompletionClient( ## Groq API moolama AI model-ah connect panni, namma agents use panna model client object create panrom.
    model="openai/gpt-oss-20b",
    api_key="gsk_",
    base_url="ht", ## Groq API server-oda endpoint URL-ah specify panni, namma AutoGen project-ah Groq service-oda connect panna use panrom.
    model_info={  ## Model configuration details-ah specify panni, namma agents-ku model capabilities-ah define panna use panrom.
        "vision": False, ## Model-ku vision capabilities illa-nu indicate panrom.
        "function_calling": True, ## Model-ku function calling capabilities irukku-nu indicate panrom.
        "json_output": False, ## Model-ku JSON output capabilities illa-nu indicate panrom.
        "family": "unknown", ## Model family unknown-nu indicate panrom.
        "structured_output": True ## Model-ku structured output capabilities irukku-nu indicate panrom.
    }
)


# =====================================
# 2. CREATE RESEARCHER AGENT
# =====================================

researcher = AssistantAgent( ## AutoGen-la AssistantAgent class use panni, Researcher agent create panrom.
    name="Researcher",        ## Agent-ku "Researcher"-nu name assign panrom.
    model_client=model_client,  ## Agent-ku model access provide panna, earlier create panna model_client object-ah pass panrom.
    system_message="""           
    You are an AI Researcher.

    Your task:
    - Research the given topic.
    - Find important concepts.
    - Explain concepts in simple language.
    - Share useful points with the Writer.

    Do not write the complete script.
    """
)


# =====================================
# 3. CREATE WRITER AGENT     
# =====================================

writer = AssistantAgent( ## AutoGen-la AssistantAgent class use panni, Writer agent create panrom.
    name="Writer",
    model_client=model_client,
    system_message="""
    You are a Professional YouTube Script Writer.

    Your task:
    - Read the Researcher's information.
    - Create an engaging YouTube script.
    - Use simple English.
    - Include an introduction, main content and conclusion.
    - Make the script beginner-friendly.
    """
)


# =====================================
# 4. CREATE REVIEWER AGENT
# =====================================

reviewer = AssistantAgent(  ## AutoGen-la AssistantAgent class use panni, Reviewer agent create panrom.
    name="Reviewer",
    model_client=model_client,
    system_message="""
    You are a YouTube Script Reviewer.

    Your task:
    - Review the Writer's script.
    - Check clarity and accuracy.
    - Suggest improvements if necessary.
    - If the script is good, approve it.

    When the script is ready, end your response
    with the exact word: APPROVED
    """
)


# =====================================
# 5. TERMINATION CONDITION
# =====================================

termination = (   ## Team execution-ku termination condition-ah define panrom.
    TextMentionTermination("APPROVED")    ## Team execution stop aagum when the Reviewer agent response-la "APPROVED" word vandha.
    | MaxMessageTermination(9)  ## Team execution stop aagum when maximum 9 messages reach aana.
) 


# =====================================
# 6. CREATE GROUP CHAT
# =====================================

team = RoundRobinGroupChat( ## AutoGen-la RoundRobinGroupChat class use panni, multiple AI agents-ah turn-by-turn execute panna group chat create panrom.
    participants=[ ## Group chat-la irukkum participants list-ah define panrom.
        researcher, ### Researcher agent
        writer, ## Writer agent
        reviewer  ## Reviewer agent
    ],
    termination_condition=termination ## Group chat-ku termination condition-ah earlier define panna termination object-ah pass panrom.
)


# =====================================
# 7. RUN THE AI AGENTS
# =====================================

async def main(): ## Python-la asynchronous tasks-ah execute panna use panra main function define panrom.
    try:  ## Try-except block use panni, error handling implement panrom.
        task = """  
        Create a beginner-friendly YouTube script
        about AI Agents.

        Explain:
        1. What are AI Agents?
        2. How do AI Agents work?
        3. Real-world applications.
        4. Popular AI Agent frameworks.
        5. Conclusion.
        """

        result = await team.run(task=task) ## Group chat-ku task-ah pass panni, asynchronous-a execute panna use panrom. Result object-ah await keyword use panni receive panrom.

        print("\n========== FINAL OUTPUT ==========\n")

        for message in result.messages: ## Result object-la irukkum messages list-ah iterate panni, each message-ku source and content print panrom.
            print(f"\n{message.source}:") ## Message source (e.g., Researcher, Writer, Reviewer) print panrom.
            print(message.content) ## Message content print panrom.

    finally: ## Finally block use panni, regardless of success or failure, model client-ah close panna ensure panrom.
        await model_client.close() ## Model client-ah close panna use panrom.


if __name__ == "__main__": ## Python-la main script execution point-ah define panrom. If the script run aagum-nu check panrom.
    asyncio.run(main()) ## Asynchronous main function-ah execute panna use panrom.



