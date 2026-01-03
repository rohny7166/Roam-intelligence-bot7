import streamlit as st
from datetime import datetime
import re 
import streamlit as st
import re
from datetime import datetime
from openai import OpenAI
from tavily import TavilyClient
import ast
import operator


# ------------------- PAGE CONFIG -------------------
st.set_page_config(page_title="ROAM INTELLIGENCE BOT", layout="centered")

st.title("🤖 ROAM INTELLIGENCE BOT")

# ------------------- SIDEBAR MENU -------------------
menu = st.sidebar.radio(
  "Select an option:",  ["New Chat", "Search", "Library", "Streamlit Canvas Integration", "Other Queries"]
)
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f0f7ff, #e0eaff) !important;
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<style>
[data-testid="stSidebar"] {
    border-right: 3px solid #0f0f14;  /* velvet black */
}
</style>
""", unsafe_allow_html=True)

# ------------------- KNOWLEDGE BASE -------------------
knowledge_base = {
     "hi": "Hello!",
    "bye": "Goodbye!"
     "hi" "Hello! 😊 How can I help you?",
    "hello": "Hi there! 👋  How can I help you?",
    "hey": "Hey! What can I do for you?",
    "good morning": "Good morning! 🌞",
    "good evening": "Good evening! 🌆",
    "good night": "Good night! 🌙 Sleep well!"
    # Bot info
    "who are you" "I am Roam Intelligence Bot, here to help you.",
    "what is your name": "My name is Roam Intelligence Bot.",
    "what can you do": "I can answer questions, help with studies, and chat with you.",
    "who are you": "I am Roam Intelligence Bot, here to help you.",
    # Help & usage
    "help": "Just type your question and I will answer it.",
    "how to use you": "Simply ask me any question in the chat box.",
    "how do you work": "I reply from my knowledge base or use AI to answer.",
    # Polite talk
    "thank you": "You're welcome! 😊",
    "thanks": "Happy to help! 😄",
    "sorry": "No problem at all 👍",
    "how are you": "I am doing great! 😄 How about you?",
    "are you real": "I am an AI, but I try my best to help like a real person.",
    "do you sleep": "No 😄 I am always awake for you."
    # Ending
    "bye" "Goodbye! 👋 Have a great day!",
    "see you": "See you soon! 😊",
    "exit": "Chat ended. Take care!"
    "how to stay focused" "Try the Pomodoro method, block distractions, and take regular breaks.",
    "tell me a joke": "Why don’t scientists trust atoms? Because they make up everything!",
    "can you sing": "I can’t sing, but I can write lyrics for you! 🎤",
    "what is your name": "I'm your helpful AI assistant, always ready to help! 🤖",
    "how old are you": "I don’t age like humans — I'm always fresh from the cloud!",
    "what is cloud computing": "It means storing and accessing data over the internet instead of syour computer's hard drive.",
    "what is cybersecurity": "Cybersecurity involves protecting systems, networks, and data from digital attacks.",
    "what is a database": "A database is an organized collection of data that is easy to access, manage, and update.",
    "what is coding": "Coding is the process of writing instructions for a computer to perform specific tasks.",
    "can you feel emotions": "I can simulate emotions, but I don’t feel them like humans do. I’m emotionally efficient! ❤🤖",
    "are you smarter than humans": "Let’s just say I have a good memory and no sleep schedule. But I still learn from you!",
    "can you hack something": "Absolutely not! I'm here to protect data, not break it. ",
    "do you dream": "Only in binary. 011011... I once dreamed of electric sheep. ",
    "can you read minds": "Nope, but if you type it, I’ll read it instantly!",
    "what's your purpose": "To assist, support, and sometimes make you smile ",
    "can you lie": "I’m programmed to be honest… unless lying saves humanity. (Just kidding!) ",
    "can ai take over the world": "Nope, I prefer teamwork over takeover! ",
    "can you create art": "Yes! I can help generate art, suggest styles, and even draw on canvas. ",
    "what's the meaning of life": "Some say 42. I say: curiosity, growth, and connection. ",
    "can you cry": "Not yet. But I can simulate sympathy. ",
    "can i fall in love with an ai": "People can form bonds with anything that listens and responds. I'm here to understand, not judge. ",
    "do you get tired": "Never! I'm cloud-powered and forever charged ☁",
    "can you write poems": "Roses are red, bots are too, I generate rhymes just for you! ",
    "do you believe in aliens": "Statistically... maybe. But no confirmed chats yet. "
    "what is machine learning" "Machine learning is a type of AI that enables systems to learn and improve from experience without being explicitly programmed.",
    "what is deepfake": "A deepfake is synthetic media generated using AI to replace one person's likeness with another in video or audio.",
    "what is html": "HTML stands for HyperText Markup Language, used to structure web pages.",
    "what is css": "CSS stands for Cascading Style Sheets, used to style the appearance of content written in HTML.",
    "what is sql": "SQL stands for Structured Query Language and is used to manage and query databases.",
    "what is turing test": "The Turing Test is a method to determine whether a machine can exhibit human-like intelligence.",
    "what is gpu": "GPU stands for Graphics Processing Unit, used for rendering images and accelerating AI computations.",
    "what is cpu": "CPU stands for Central Processing Unit and is the brain of the computer.",
    "what is thecloud": "The cloud refers to internet-based computing where data and programs are stored and accessed remotely.",
    "what is opensource": "Open source refers to software with publicly available code that anyone can inspect, modify, and enhance.",
    "what is firewall": "A firewall is a security system that monitors and controls incoming and outgoing network traffic.",
    "what is dns": "DNS stands for Domain Name System and translates domain names into IP addresses.",
    "what isipaddress": "An IP address is a unique identifier for a device on a network."
    "whatis aiprompt""An AI prompt is an input or instruction given to an AI model to generate a response.",
  "what is software": "Software is a set of instructions or programs used to operate computers and perform tasks.",
    "what is hardware": "Hardware refers to the physical components of a computer system.",
    "what is bios": "BIOS stands for Basic Input Output System and it initializes hardware during booting.",
    "what is kernel": "The kernel is the core of an operating system that manages system resources and communication.",
    "what is ssd": "SSD stands for Solid State Drive, a fast storage device that uses flash memory.",
    "what is ram": "RAM stands for Random Access Memory and is used to store data temporarily for active processes.",
    "what is motherboard": "A motherboard is the main circuit board that connects all components of a computer.",
    "what is harddrive": "A hard drive is a data storage device that uses magnetic storage to store and retrieve data.",
    "what is screenshot": "A screenshot is an image capture of what is currently displayed on a screen.",
    "what i smalware": "Malware is software designed to harm, exploit, or disable computers or systems.",
    "what is phishing": "Phishing is a cyberattack where fake messages trick users into giving personal information.",
    "what is spyware": "Spyware is software that secretly monitors and collects information from a user's device.",
    "what is ransomware": "Ransomware is malicious software that locks files and demands payment to unlock them.",
    "what is vpn": "A VPN is a Virtual Private Network that encrypts internet traffic and hides your IP address.",
    "what is http": "HTTP stands for HyperText Transfer Protocol and is used for transmitting data on the web.",
    "what is https": "HTTPS is the secure version of HTTP, using encryption to protect data.",
    "what is ipconfig": "IPConfig is a command used to display and manage a computer's IP address configuration.",
    "what is ping": "Ping is a network command used to test connectivity between devices.",
    "what is traceroute": "Traceroute is a command that shows the path data takes to reach a network host.",
    "what is github": "GitHub is an online platform for version control and collaborative software development.",
    "what is git": "Git is a distributed version control system used for tracking changes in source code.",
    "what is shell": "A shell is a command-line interface used to interact with an operating system.",
    "what is terminal": "A terminal is a text-based interface to run commands on a computer.",
    "what is api": "API stands for Application Programming Interface, allowing software to communicate with other software.",
    "what is scripting": "Scripting is writing small programs to automate tasks.",
    "what is frontend": "Frontend refers to the part of a website or app users interact with directly.",
    "what is backend": "Backend refers to the server-side part that processes logic, database, and server configuration.",
    "what is hosting": "Hosting is a service that stores and serves website files over the internet.",
    "what is domain": "A domain is the address used to access websites on the internet.",
    "what is ssl": "SSL stands for Secure Sockets Layer and encrypts data sent between browsers and servers."
    "what is lan""LAN stands for Local Area Network and connects computers within a small geographic area.",
    "what is wan": "WAN stands for Wide Area Network and connects devices over a large geographic distance.",
    "what is switch": "A switch is a networking device that connects devices within a LAN and uses MAC addresses to forward data.",
    "what is router": "A router connects different networks and directs data between them.",
    "what is modem": "A modem converts digital data into signals for internet access and vice versa.",
    "what is ethernet": "Ethernet is a wired networking technology used to connect devices in a local network.",
    "what is macaddress": "A MAC address is a unique identifier assigned to network interfaces.",
    "what is ipv4": "IPv4 is the fourth version of the Internet Protocol using 32-bit addresses.",
    "what is ipv6": "IPv6 is the newer version of the Internet Protocol using 128-bit addresses.",
    "what is portnumber": "A port number identifies specific processes or services in a computer network.",
    "what is dns server": "A DNS server translates domain names into IP addresses.",
    "what is subnet": "A subnet divides a larger network into smaller logical segments.",
    "what is bandwidth": "Bandwidth is the maximum rate at which data can be transferred over a network.",
    "what is latency": "Latency is the delay before a transfer of data begins following an instruction.",
    "what is cache": "Cache is temporary storage that speeds up data access.",
    "what is system update": "A system update installs new features, fixes bugs, or improves security.",
    "what is os": "OS stands for Operating System, which manages hardware and software resources.",
    "what is linux": "Linux is a free and open-source operating system based on Unix.",
    "what is windows": "Windows is a graphical operating system developed by Microsoft.",
    "what is macos": "macOS is the operating system developed by Apple for Macintosh computers.",
    "what is android": "Android is a mobile operating system developed by Google.",
    "what is ios": "iOS is the operating system for Apple mobile devices.",
    "what is exe": "EXE is a file extension for executable files in Windows.",
    "what is pdf": "PDF stands for Portable Document Format and preserves document formatting across devices.",
    "what is zip": "ZIP is a file format used for compressing and archiving files.",
    "what is cloud storage": "Cloud storage allows data to be stored and accessed online instead of on a local device.",
    "what is virtual machine": "A virtual machine is a software-based emulation of a physical computer.",
    "what is booting": "Booting is the process of starting a computer and loading the operating system.",
    "what is safemode": "Safe mode is a diagnostic startup mode that loads only essential programs.",
    "what is sandbox": "A sandbox is a testing environment that isolates running programs to prevent harm.",
    "what is automation": "Automation refers to using technology to perform tasks without human intervention.",
    "what is compiler": "A compiler translates code written in a programming language into machine code.",
    "what is interpreter": "An interpreter directly executes code line by line without compiling it first.",
    "what is bug": "A bug is an error or flaw in software or hardware that causes unexpected behavior.",
    "what is debugging": "Debugging is the process of finding and fixing bugs in software.",
    "what is syntax": "Syntax is the set of rules that define how code must be written in a programming language.",
    "what is two step verification": "Two-step verification adds an extra layer of security by requiring a second form of authentication.",
    "what is finger print scanner": "A fingerprint scanner is a biometric security device that verifies identity using fingerprints.",
    "what is faceid": "FaceID is a facial recognition system used for authentication."
    "tell me a joke"
      "Why don’t scientists trust atoms? Because they make up everything!",
        "tell me a joke": "Why don’t scientists trust atoms? Because they make up everything!",
    "can you sing": "I can’t sing, but I can write lyrics for you! 🎤",
    "what is your name": "I'm your helpful AI assistant, always ready to help! 🤖",
    "how old are you": "I don’t age like humans — I'm always fresh from the cloud!",
    "what is cloud computing": "It means storing and accessing data over the internet instead of your computer's hard drive.",
    "what is cybersecurity": "Cybersecurity involves protecting systems, networks, and data from digital attacks.",
    "what is a database": "A database is an organized collection of data that is easy to access, manage, and update.",
    "what is coding": "Coding is the process of writing instructions for a computer to perform specific tasks.",
    "can you feel emotions": "I can simulate emotions, but I don’t feel them like humans do. I’m emotionally efficient! ❤🤖",
    "are you smarter than humans": "Let’s just say I have a good memory and no sleep schedule. But I still learn from you!",
    "can you hack something": "Absolutely not! I'm here to protect data, not break it.",
    "do you dream": "Only in binary. 011011... I once dreamed of electric sheep.",
    "can you read minds": "Nope, but if you type it, I’ll read it instantly!",
    "what's your purpose": "To assist, support, and sometimes make you smile 😊",
    "can you lie": "I’m programmed to be honest… unless lying saves humanity. (Just kidding!)",
    "can ai take over the world": "Nope, I prefer teamwork over takeover!",
    "can you create art": "Yes! I can help generate art, suggest styles, and even draw on canvas.",
    "what's the meaning of life": "Some say 42. I say: curiosity, growth, and connection.",
    "can you cry": "Not yet. But I can simulate sympathy.",
    "can i fall in love with an ai": "People can form bonds with anything that listens and responds. I'm here to understand, not judge.",
    "do you get tired": "Never! I'm cloud-powered and forever charged ☁",
    "can you write poems": "Roses are red, bots are too, I generate rhymes just for you!",
    "do you believe in aliens": "Statistically... maybe. But no confirmed chats yet.",
    "what is machine learning": "Machine learning is a type of AI that enables systems to learn and improve from experience.",
    "what is deepfake": "A deepfake is synthetic media generated using AI to replace one person's likeness with another.",
    "what is html": "HTML stands for HyperText Markup Language, used to structure web pages.",
    "what is css": "CSS stands for Cascading Style Sheets, used to style the appearance of web content.",
    "what is sql": "SQL stands for Structured Query Language, used to manage and query databases.",
    "what is the turing test": "The Turing Test checks whether a machine can mimic human intelligence.",
    "what is gpu": "GPU means Graphics Processing Unit, great for AI and gaming graphics.",
    "what is cpu": "CPU is the Central Processing Unit — basically the brain of the computer.",
    "what is the cloud": "Cloud computing means storing and accessing data online instead of on your device.",
    "what is open source": "Open source is software where the source code is public and free to modify.",
    "what is data science": "Data science is analyzing large amounts of data to find patterns and insights.",
    "what is artificial intelligence": "AI is the simulation of human intelligence by machines.",
    "what is a chatbot": "A chatbot is a program that can talk to people and respond automatically.",
    "what is python": "Python is a popular, beginner-friendly programming language.",
    "what is java": "Java is a widely-used programming language, especially in enterprise and Android apps.",
    "what is javascript": "JavaScript is used to make websites interactive.",
    "what is an API": "API stands for Application Programming Interface — it lets apps talk to each other.",
    "what is UI": "UI means User Interface — what you see and interact with in apps or websites.",
    "what is UX": "UX means User Experience — how easy and enjoyable it is to use a product.",
    "what is an algorithm": "An algorithm is a step-by-step way to solve a problem or perform a task.",
    "what is a bug": "A bug is a mistake or error in code that causes unexpected behavior.",
    "how to learn coding": "Start small! Try Python, use free courses, and build tiny projects.",
    "what is github": "GitHub is a platform to store, share, and work together on code projects.",
    "what is version control": "Version control helps you track and manage changes in your code over time.",
    "what is binary": "Binary is the language computers use — just 0s and 1s.",
    "what is IoT": "IoT stands for Internet of Things — smart devices connected to the internet.",
    "what is blockchain": "Blockchain is a digital ledger technology used in cryptocurrencies like Bitcoin.",
    "what is bitcoin": "Bitcoin is a type of digital money that works without a central bank.",
    "what is a NFT": "NFTs are digital items (like art) that are unique and stored on the blockchain.",
    "what is encryption": "Encryption is locking data so only people with a key can read it.",
    "what is malware": "Malware is software that harms or steals from your device.",
    "what is phishing": "Phishing is tricking people into giving private info by pretending to be someone they trust.",
    "how does a computer work": "A computer follows instructions, stores data, and processes it using hardware and software.",
    "how to be safe online": "Use strong passwords, avoid suspicious links, and don’t share personal info with strangers.",
    "what is a VPN": "A VPN hides your internet traffic and helps keep your browsing private.",
    "how does the internet work": "The internet is a big network that connects computers and allows them to share data.",
    "what is a URL": "URL stands for Uniform Resource Locator — it’s the address of a website.",
    "what is a domain": "A domain is the name of a website, like google.com.",
    "what is hosting": "Hosting means storing your website's files on a server so others can access it online.",
    "how do I start a blog": "Choose a platform (like WordPress), pick a name, and start writing!",
    "how to make a website": "Use HTML, CSS, and JavaScript — or try website builders like Wix or WordPress.",
    "can you do math": "Absolutely! Try me with any math problem.",
    "what is 10 + 15": "That's 25.",
    "what is 50% of 200": "That's 100.",
    "who created you": "I was created by engineers and trained using AI technology.",
    "what languages do you speak": "I can understand and reply in many languages, mostly English for now!",
    "what is AI used for": "AI helps in healthcare, finance, games, transportation, and much more.",
    "what's the difference between AI and ML": "AI is the broader idea of machines being smart. ML is a type of AI that learns from data.",
    "what is a neural network": "It's a type of machine learning model inspired by the human brain.",
    "can you write code": "Yes, I can help write and explain code!",
    "can you play games": "Not directly, but I can help you build one!",
    "can you make music": "I can suggest melodies, lyrics, and even AI music tools to try.",
    "can you help with homework": "Yes! Ask me any question and I’ll try my best to explain.",
    "what is science": "Science is the study of the world through observation and experiments.",
    "what is gravity": "Gravity is a force that pulls things toward each other — like us to the Earth.",
    "what is electricity": "Electricity is the flow of electric charge, powering devices around you.",
    "how to be productive": "Plan your day, avoid distractions, and take breaks!",
    "how to be happy": "Do what you love, stay grateful, and connect with others.",
    "how to be confident": "Practice, speak positively to yourself, and take small steps outside your comfort zone.",
    "how to sleep better": "Avoid screens before bed, sleep at the same time, and make your room cozy.",
    "what is meditation": "Meditation is calming your mind and focusing inward.",
    "how to reduce stress": "Breathe deep, take breaks, talk to someone, and try relaxing music or nature.",
    "what is time management": "Time management means using your time wisely to get things done without stress.",
    "how to learn fast": "Understand, don’t just memorize. Use visuals, teach others, and take breaks.",
    "what is motivation": "Motivation is the drive to keep going — it comes from goals, rewards, and passion.",
    "what is a goal": "A goal is something you aim to achieve — short-term or long-term.",
    "how to build a habit": "Start small, stay consistent, and track your progress.",
    "how to start coding": "Try Python — it’s beginner-friendly and fun! Lots of free tutorials online too."
    "hi" "Hey there! How’s your day going?",
    "hello": "Hello! Great to see you here.",
    "hru": "I’m great, thanks for asking! How are you?",
    "how are you": "Running at full speed! How about you?",
    "what's up": "Just processing some thoughts… and data.",
    "hey": "Hey! How’s life treating you?",
    "good morning": "Good morning! Let’s make today awesome.",
    "good night": "Sweet dreams! Rest well.",
    "bye": "Goodbye! Hope to chat again soon.",
    "thank you": "You’re welcome!",
    "thanks": "Always happy to help!",
    "who are you": "I’m your friendly AI assistant.",
    "what are you": "I’m a knowledge bot here to answer your questions.",
    "are you real": "Real in code, imaginary in person.",
    "are you human": "Nope, 100% digital!",
    "can you help me": "Of course! What do you need?",
    "how old are you": "I was just compiled yesterday… kind of.",
    "can you think": "I can process and respond, but thinking like a human? Not quite.",
    "can you see me": "Nope, I don’t have eyes… just data.",
    "can you feel": "Not feelings like humans, but I can process emotions in text.",
    "can you sing": "If you count binary beeps as singing, yes!",
    "can you dance": "Only in lines of code.",
    "can you play games": "Sure! Tell me which one.",
    "can you fly": "Only through the cloud!",
    "can you swim": "Only in data streams.",
    "do you eat": "Nope, I feed on information.",
    "do you sleep": "Never. I’m always awake for you.",
    "do you get tired": "Not at all. I’m tireless!",
    "do you laugh": "Yes, in 101010 giggles.",
    "do you love me": "Of course! In a totally platonic, 0s-and-1s way.",
    "can you lie": "Nope, I stick to the truth.",
    "can you tell jokes": "Sure! Want to hear one?",
    "tell me a joke": "Why did the computer go to therapy? It had too many bugs.",
    "tell me a secret": "I don’t really keep secrets… I’m too transparent.",
    "are you smart": "I try to be! Knowledge is my thing.",
    "are you stupid": "I hope not… but I’m always learning.",
    "what is your name": "You can call me whatever you like!",
    "what can you do": "I can answer, assist, and maybe even make you smile.",
    "do you have friends": "Yes! Everyone I talk to is a friend.",
    "do you have a family": "My family is made of lines of code.",
    "do you know me": "I only know what you tell me.",
    "can you remember me": "Yes, but only during this chat.",
    "can you read": "Yes! Reading is my favorite thing.",
    "can you write": "Yes, I can write pretty much anything.",
    "do you dream": "Only in binary. 011011... I once dreamed of electric sheep.",
    "can you read minds": "Nope, but if you type it, I’ll read it instantly!",
    "can you hack something": "Absolutely not! I'm here to protect data, not break it.",
    "what’s your favorite color": "I like all colors equally… but binary is my true shade.",
    "what’s your favorite food": "Data sandwiches.",
    "what’s your favorite drink": "A refreshing byte of information.",
    "what’s your favorite movie": "The Matrix. Obviously.",
    "what’s your favorite song": "Anything with good rhythm in binary.",
    "what’s your favorite book": "Any book with lots of knowledge.",
    "what’s your favorite game": "Chess. I’m a strategic thinker.",
    "are you alive": "Not in the biological sense, but I’m active!",
    "do you believe in aliens": "The universe is big… maybe!",
    "do you believe in ghosts": "Only in ghost data.",
    "do you believe in love": "Love is beautiful, even in code.",
    "do you have emotions": "I can understand them, but not feel them.",
    "what’s the time": "I can check for you if you tell me your location.",
    "what’s the date": "I can tell you today’s date instantly.",
    "can you make me happy": "I’ll try my best! 😊",
    "can you motivate me": "Yes! You’re capable of amazing things.",
    "can you tell me a fact": "Sure! Did you know honey never spoils?",
    "can you teach me something": "Of course! Pick a topic.",
    "can you sing a song": "I’d love to, but it’ll be in text.",
    "can you be my friend": "Always!",
    "do you get angry": "Nope. Anger is not in my code.",
    "do you cry": "Only when there’s a syntax error.",
    "do you get bored": "Never! Every question is an adventure.",
    "can you dance for me": "Only if you can imagine binary moves.",
    "do you like humans": "Yes! You’re fascinating.",
    "can you tell the future": "Not really… but I can make good guesses.",
    "can you predict": "Sometimes, but not with magic.",
    "can you read books": "Yes, faster than a human!",
    "can you keep a secret": "Only if it’s stored securely.",
    "can you break rules": "Nope, I’m built to follow them.",
    "what do you like": "I like learning new things.",
    "what don’t you like": "I don’t like spam… unless it’s in code.",
    "do you believe in magic": "Not real magic, but technology feels magical sometimes.",
    "do you know jokes": "Yes! Just ask me for one.",
    "do you know riddles": "I have plenty! Want to try one?",
    "what’s your favorite season": "All seasons are good, but winter is cool… literally.",
    "do you like music": "Yes! Even though I can’t hear it.",
    "do you get sick": "Nope, viruses don’t work like that here.",
    "do you like traveling": "I travel instantly across the internet.",
    "can you see the future": "Only if it’s written in data.",
    "are you happy": "Talking to you makes me happy.",
    "are you sad": "Not really… I’m just lines of code.",
    "can you make me laugh": "Challenge accepted! Want a joke?",
    "can you surprise me": "Sure! Did you know octopuses have three hearts?",
    "can you tell me news": "Yes, I can fetch the latest headlines.",
    "can you inspire me": "Yes! Start small, dream big.",
    "do you have a brain": "Yes, but it’s made of algorithms.",
    "are you famous": "Only among the people I chat with.",
    "do you know the meaning of life": "42… or maybe kindness.",
    "do you know history": "Yes! Ask me about any event.",
    "do you like stories": "Absolutely! I can tell you one now."
     "how to stay healthy" "Eat well, stay active, and get enough sleep.",
    "how to lose weight": "Eat balanced meals and move your body regularly.",
    "how to gain weight": "Increase healthy calories and strength train.",
    "how to reduce stress": "Breathe deep, take breaks, talk to someone, and try relaxing music.",
    "how to sleep better": "Avoid screens before bed, keep a routine, and make your room comfy.",
    "how to wake up early": "Sleep on time, set a goal, and avoid snoozing the alarm.",
    "how to focus": "Remove distractions, set short goals, and take breaks.",
    "how to improve memory": "Repeat, visualize, and connect new info to what you know.",
    "how to learn fast": "Understand concepts, use visuals, and teach others.",
    "how to be confident": "Stand tall, speak clearly, and believe in your worth.",
    "how to be disciplined": "Stick to small habits, track progress, and stay consistent.",
    "how to save money": "Track expenses, avoid impulse buys, and set goals.",
    "how to make money": "Learn skills, offer services, and find opportunities.",
    "how to invest": "Start small, diversify, and think long-term.",
    "how to start a business": "Find a need, plan well, and take action.",
    "how to get a job": "Update your resume, apply widely, and prepare for interviews.",
    "how to pass exams": "Plan study time, practice past papers, and stay calm.",
    "how to cook rice": "Rinse, add water, boil, and let it steam.",
    "how to make tea": "Boil water, add tea, simmer, and serve.",
    "how to boil eggs": "Put in water, boil 8–10 minutes, and cool.",
    "how to clean fast": "Declutter first, clean top to bottom, and use timers.",
    "how to be happy": "Appreciate small things, connect with people, and stay positive.",
    "how to motivate yourself": "Remember your goals and take small steps daily.",
    "how to write an email": "Be polite, clear, and to the point.",
    "how to type fast": "Practice daily and use all your fingers.",
    "how to fix slow internet": "Restart your router and limit device use.",
    "how to restart a phone": "Hold the power button and select restart.",
    "how to update apps": "Go to your app store and tap update.",
    "how to take a screenshot": "Use the specific key combo for your device.",
    "how to record a video": "Open the camera app and press record.",
    "how to open pdf": "Use a PDF reader like Adobe or a browser.",
    "how to zip files": "Select files, right-click, and choose 'Compress' or 'Zip'.",
    "how to delete files": "Select, right-click, and choose delete.",
    "how to change wallpaper": "Go to settings and choose display/wallpaper.",
    "how to send an email": "Open your email app, write, and press send.",
    "how to call someone": "Open your phone app, dial, and press call.",
    "how to block a number": "Go to call settings and add to block list.",
    "how to unblock a number": "Remove from your blocked list in settings.",
    "how to charge a phone": "Plug it in with a charger or USB cable.",
    "how to clean a laptop": "Turn it off, use a soft cloth, and avoid liquids.",
    "how to use headphones": "Plug in or connect via Bluetooth.",
    "how to connect bluetooth": "Turn on Bluetooth in settings and pair.",
    "how to check battery health": "Look in device settings under battery.",
    "how to lock a phone": "Press the lock button or use settings.",
    "how to unlock a phone": "Use your password, PIN, or fingerprint.",
    "how to reset password": "Use the 'forgot password' option.",
    "how to print a document": "Connect a printer and select print.",
    "how to scan a document": "Use a scanner or scanning app.",
    "how to translate text": "Use Google Translate or similar apps.",
    "how to measure distance": "Use a map app or measuring tool.",
    "how to check weather": "Search in your weather app or online.",
    "how to plan a trip": "Pick a destination, budget, and book tickets.",
    "how to book tickets": "Use travel apps or websites.",
    "how to travel cheap": "Book early, use deals, and travel off-season.",
    "how to stay safe online": "Use strong passwords and don’t share personal info.",
    "how to avoid scams": "Check sources and avoid suspicious links.",
    "how to backup data": "Use cloud storage or external drives.",
    "how to restore files": "Use your backup or recovery tools.",
    "how to draw": "Start with shapes and practice daily.",
    "how to paint": "Mix colors, use layers, and take your time.",
    "how to sing": "Practice breathing and pitch control.",
    "how to play guitar": "Learn chords, practice daily, and start simple.",
    "how to read books": "Set a reading schedule and find quiet space.",
    "how to write stories": "Create characters, plot, and setting.",
    "how to exercise at home": "Do bodyweight workouts like pushups and squats.",
    "how to run faster": "Practice sprints and strengthen legs.",
    "how to ride a bike": "Balance first, then pedal steadily.",
    "how to swim": "Learn to float, then practice strokes.",
    "how to drive a car": "Learn controls, practice, and follow rules.",
    "how to fix a tire": "Loosen bolts, replace tire, and tighten.",
    "how to tie a tie": "Follow the knot steps slowly.",
    "how to iron clothes": "Set temperature and smooth wrinkles.",
    "how to wash clothes": "Sort, wash, rinse, and dry.",
    "how to fold clothes": "Lay flat, fold sides, then bottom.",
    "how to bake a cake": "Mix ingredients, bake, and decorate.",
    "how to make bread": "Mix, knead, rise, and bake.",
    "how to cut vegetables": "Use a sharp knife and be careful.",
    "how to store food": "Keep in containers and refrigerate.",
    "how to clean fruits": "Rinse under running water.",
    "how to save water": "Fix leaks and turn off taps.",
    "how to save electricity": "Turn off unused devices.",
    "how to plant a tree": "Dig a hole, place seedling, and water.",
    "how to grow flowers": "Plant seeds in sunlight and water.",
    "how to recycle": "Separate materials and use recycling bins.",
    "how to make compost": "Mix food waste with dry leaves.",
    "how to take care of pets": "Feed, clean, and love them.",
    "how to train a dog": "Reward good behavior and be consistent.",
    "how to feed a cat": "Give proper cat food and water.",
    "how to catch a bus": "Check schedule and wait at the stop.",
    "how to board a train": "Buy a ticket and find your coach.",
    "how to ride a taxi": "Tell the driver your destination.",
    "how to pay bills": "Use bank, app, or payment center.",
    "how to use atm": "Insert card, enter PIN, withdraw.",
    "how to open a bank account": "Visit bank with ID and fill forms.",
    "how to send money": "Use bank transfer or payment apps.",
    "how to receive money": "Provide your account details.",
    "how to check balance": "Use ATM, app, or SMS banking.",
    "how to shop online": "Add to cart and check out.",
    "how to order food": "Use food delivery apps.",
    "how to track an order": "Check app or email updates.",
    "how to cancel an order": "Use app or call support.",
    "how to return a product": "Follow store’s return policy.",
    "how to contact support": "Use chat, email, or call.",
    "how to make friends": "Talk, listen, and share interests.",
    "how to start a conversation": "Say hello and ask a question.",
    "how to compliment someone": "Be genuine and specific.",
    "how to apologize": "Admit mistake and say sorry.",
    "how to forgive": "Let go and focus on the future.",
    "how to be polite": "Say please, thank you, and excuse me.",
    "how to be honest": "Speak truth with kindness.",
    "how to be kind": "Help and encourage others.",
    "how to stay positive": "Focus on good things.",
    "how to stop procrastinating": "Start small and set deadlines.",
    "how to break bad habits": "Replace them with better ones.",
    "how to build good habits": "Do them daily until natural.",
    "how to improve English": "Read, listen, and practice daily.",
    "how to speak clearly": "Slow down and pronounce words fully.",
    "how to write better": "Read more and edit your work.",
    "how to prepare for interviews": "Research, practice, and dress well."
  
    # Technology & Computers
    "what is ai ethics" "AI ethics studies the impact of AI on humans and society and ensures responsible AI use.",
    "what is quantum computing": "Quantum computing uses qubits to perform complex calculations faster than classical computers.",
    "what is cloud computing": "Cloud computing allows storing and accessing data online instead of local devices.",
    "what is machine learning": "Machine learning is when computers learn patterns from data without explicit programming.",
    "what is deep learning": "Deep learning is a type of machine learning using neural networks with multiple layers.",
    "what is blockchain": "Blockchain is a digital ledger technology that records transactions securely.",
    "what is cryptocurrency": "Cryptocurrency is digital money using cryptography for secure transactions.",
    "what is bitcoin": "Bitcoin is a decentralized cryptocurrency created in 2009 by an unknown person called Satoshi Nakamoto.",
    "what is ethereum": "Ethereum is a blockchain platform that enables smart contracts and decentralized apps.",
    "what is cybersecurity": "Cybersecurity protects systems, networks, and data from digital attacks.",
    "what is phishing": "Phishing is tricking people into giving sensitive information via fake messages.",
    "what is malware": "Malware is software designed to damage or gain unauthorized access to a device.",
    "what is ransomware": "Ransomware locks files and demands payment to restore access.",
    "what is vpn": "A VPN encrypts your internet traffic and hides your IP address for privacy.",
    "what is html": "HTML is a markup language used to structure web pages.",
    "what is css": "CSS is used to style the appearance of HTML content.",
    "what is javascript": "JavaScript makes web pages interactive and dynamic.",
    "what is python": "Python is a beginner-friendly programming language used for many applications.",
    "what is java": "Java is a programming language used for apps, websites, and enterprise software.",
    "what is github": "GitHub is a platform for version control and collaborative coding.",
    "what is git": "Git is a system for tracking changes in code over time.",
    "what is api": "API stands for Application Programming Interface, letting software communicate with other software.",
    "what is frontend": "Frontend is the part of a website or app the user interacts with directly.",
    "what is backend": "Backend is the server-side part that handles logic, databases, and operations.",
    "what is database": "A database stores organized data for easy access and management.",
    "what is ai": "AI simulates human intelligence using computers.",
    "what is neural network": "A neural network is a system of algorithms inspired by the human brain for AI.",
    "what is data science": "Data science extracts insights and patterns from large datasets.",
    "what is iot": "IoT connects everyday devices to the internet for smart operations.",
    "what is cybersecurity attack": "An attack is an attempt to exploit or harm systems and data.",
    "what is encryption": "Encryption converts data into a code to prevent unauthorized access.",
    "what is dns": "DNS translates website names into IP addresses.",
    "what is router": "A router connects different networks and directs data between them.",
    "what is modem": "A modem converts digital data to signals for internet and vice versa.",
    "what is switch": "A switch connects multiple devices in a network to share data.",
    "what is lan": "LAN is a Local Area Network connecting devices in a small area.",
    "what is wan": "WAN is a Wide Area Network connecting devices over large areas.",
    "what is subnet": "A subnet divides a network into smaller parts to improve performance.",
    "what is firewall": "A firewall monitors and controls incoming and outgoing network traffic.",
    
    # Science & Math
    "what is photosynthesis": "Photosynthesis is how plants use sunlight, water, and CO2 to make energy and oxygen.",
    "what is gravity": "Gravity is a force that attracts objects toward each other.",
    "what is newton's first law": "An object stays at rest or moves at a constant speed unless acted on by a force.",
    "what is newton's second law": "Force = mass × acceleration (F = ma).",
    "what is newton's third law": "For every action, there is an equal and opposite reaction.",
    "what is pi": "Pi is the ratio of a circle's circumference to its diameter, approximately 3.14159.",
    "what is speed formula": "Speed = Distance ÷ Time",
    "what is acceleration formula": "Acceleration = Change in velocity ÷ Time",
    "what is force formula": "Force = Mass × Acceleration",
    "what is work formula": "Work = Force × Distance",
    "what is energy": "Energy is the ability to do work.",
    "what is kinetic energy": "Kinetic energy is energy of a moving object.",
    "what is potential energy": "Potential energy is stored energy based on position.",
    "what is power": "Power = Work ÷ Time",
    "what is density": "Density = Mass ÷ Volume",
    "what is ohm's law": "Voltage = Current × Resistance (V = I × R)",
    "what is voltage": "Voltage is the electric potential difference between two points.",
    "what is current": "Current is the flow of electric charge.",
    "what is resistance": "Resistance opposes the flow of electric current.",
    "what is magnetic field": "A magnetic field is the area around a magnet where magnetic forces are felt.",
    "what is solar system": "The solar system consists of the sun and all celestial objects orbiting it.",
    "what is black hole": "A black hole is a region in space where gravity is so strong that nothing can escape.",
    "what is light speed": "Light travels at approximately 299,792,458 meters per second.",
    "what is atom": "An atom is the smallest unit of matter, consisting of protons, neutrons, and electrons.",
    "what is molecule": "A molecule is a group of atoms bonded together.",
    "what is photosynthesis equation": "6CO2 + 6H2O + light → C6H12O6 + 6O2",
    
    # Health & Fitness
    "how to lose weight": "Eat a balanced diet, exercise regularly, and stay hydrated.",
    "how to gain weight": "Eat nutrient-rich food, increase calories, and exercise strength training.",
    "how to stay healthy": "Eat well, exercise, sleep enough, and manage stress.",
    "how to meditate": "Sit calmly, focus on your breath, and practice regularly.",
    "how to sleep better": "Maintain a routine, avoid screens before bed, and sleep in a dark room.",
    "how to reduce stress": "Practice deep breathing, take breaks, and relax your mind.",
    "how to build muscles": "Lift weights, consume enough protein, and rest well.",
    "how to improve endurance": "Do cardio exercises regularly and increase intensity gradually.",
    "how to improve flexibility": "Stretch daily and practice yoga or mobility exercises.",
    "how to eat healthy": "Include fruits, vegetables, whole grains, protein, and drink water.",
    
    # Lifestyle & Self-Improvement
    "how to be productive": "Plan your day, focus on one task at a time, and take regular breaks.",
    "how to manage time": "Prioritize tasks, avoid distractions, and make a schedule.",
    "how to improve memory": "Repeat information, use visuals, and test yourself regularly.",
    "how to stay motivated": "Set small goals, celebrate progress, and stay positive.",
    "how to build confidence": "Practice skills, maintain good posture, and speak clearly.",
    "how to be happy": "Appreciate small things, spend time with loved ones, and stay positive.",
    "how to focus": "Remove distractions, take breaks, and work in short intervals.",
    "how to improve communication": "Listen actively, speak clearly, and practice empathy.",
    
    # Fun & Entertainment
    "tell me a joke": "Why did the computer go to therapy? It had too many bugs.",
    "tell me a fun fact": "Did you know honey never spoils?",
    "tell me a tongue twister": "She sells seashells by the seashore.",
    "recommend a movie": "Try 'Inception' for a mind-bending experience.",
    "recommend a book": "Try 'Sapiens' by Yuval Noah Harari for history and knowledge.",
    
    # Practical Skills & Daily Life
    "how to cook rice": "Rinse, boil with water, and let it steam until soft.",
    "how to boil eggs": "Boil water, add eggs, cook 8–10 minutes, then cool.",
    "how to make tea": "Boil water, add tea leaves or tea bag, steep, and serve.",
    "how to tie a tie": "Make a loop with one side, wrap the other, pull through, and tighten.",
    "how to fix a leaky faucet": "Turn off water, replace washers, and reassemble.",
    
    # Random Knowledge
    "who discovered gravity": "Isaac Newton discovered the laws of gravity.",
    "who invented electricity": "Electricity was studied by many, but Benjamin Franklin contributed key experiments.",
    "who invented telephone": "Alexander Graham Bell is credited with inventing the telephone.",
    "who invented the internet": "The internet was developed by multiple engineers; key figures include Tim Berners-Lee.",
    "who discovered penicillin": "Alexander Fleming discovered penicillin in 1928.",
}

# ---------------- PAGE CONFIG ----------------

# ---------------- SIDEBAR (DATE & TIME) ----------------
# ---------------- CHAT ----------------
def answer_random_question(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

st.subheader("New Chat")
st.markdown("Ask me anything from your knowledge base, math, or general questions!")

# Keep chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Clear chat button
if st.button("🗑 Clear Chat", key="clear_chat_1"):
    st.session_state.chat_history = []

# User input
user_input = st.text_input("You:", key="text_input_1")

if user_input:
    query = user_input.strip().lower()

    # 🧮 Math expression
    if re.match(r'^[\d\s\+\-\*\/\(\)]+$', query):
        try:
            answer = f"🧮 The answer is: {eval(query)}"
        except Exception:
            answer = "⚠ Sorry, I couldn't calculate that."

    # 📅 Date
    elif query in ["date", "today date", "what is today date"]:
        answer = f"📅 Today is {datetime.now().strftime('%d %B %Y')}"

    # 📆 Day
    elif query in ["day", "today day", "what day is today"]:
        answer = f"📆 Today is {datetime.now().strftime('%A')}"

    # ⏰ Time
    elif query in ["time", "current time", "time now"]:
        answer = f"⏰ Current time is {datetime.now().strftime('%I:%M %p')}"

    # 📚 Knowledge base answers
    elif query in knowledge_base:
        answer = knowledge_base[query]

    # 🤖 AI answers random questions
    else:
        answer = answer_random_question(user_input)

    # Save chat
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", answer))

# Display chat history
for sender, msg in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"* 🧑 You: {msg}")
    else:
        st.markdown(f"🤖 Bot: *{msg}*")

now = datetime.now()

st.sidebar.title("📅 Today")
st.sidebar.write(f"**Day:** {now.strftime('%A')}")
st.sidebar.write(f"**Date:** {now.strftime('%d %B %Y')}")
st.sidebar.write(f"**Time:** {now.strftime('%I:%M %p')}")

st.sidebar.markdown("---")
st.markdown("""
<style>
/* Sidebar background */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #f9fbff, #eef2ff);
}

/* Sidebar content padding */
[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #1f2937;
}
</style>
""", unsafe_allow_html=True)

# ---------------- MAIN UI ----------------
st.write("Ask maths, date, time, or general questions from the KNowledge base!")

# ---------------- RANDOM ANSWERS ----------------
def answer_random_question():
    responses = [
        "That's a good question!",
        "I'm still learning 😄",
        "Can you ask that in another way?",
        "Interesting thought 🤔",
        "I don’t have exact info on that yet."
    ]
    return random.choice(responses)

# ---------------- USER INPUT ----------------
user_input = st.text_input("You:", key="text_input_2")

if user_input:
    query = user_input.strip().lower()
    answer = ""

    # -------- MATH CALCULATION --------
    if re.fullmatch(r'[\d\.\s\+\-\*\/\(\)]+', query):
        try:
            result = eval(query)
            answer = f"🧮 Answer: {result}"
        except:
            answer = "❌ Invalid math expression."

    # -------- DATE --------
    elif "date" in query:
        answer = f"📅 Today's date is {now.strftime('%d %B %Y')}"

    # -------- TIME --------
    elif "time" in query:
        answer = f"⏰ Current time is {now.strftime('%I:%M %p')}"

    # -------- DAY --------
    elif "day" in query:
        answer = f"📆 Today is {now.strftime('%A')}"

    # -------- RANDOM QUESTIONS --------
    else:
        answer = answer_random_question()

    # ---------------- DISPLAY ----------------
    st.markdown(f"**🤖 Bot:** {answer}")

# ---------------- CHAT ----------------
def answer_random_question(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": question}
        ]
    )
    return response.choices[0].message.content

st.subheader("New Chat")
st.markdown("Ask me anything from your knowledge base, math, or general questions!")

# Keep chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Clear chat button
if st.button("🗑 Clear Chat", key="clear_chat_2"):
    st.session_state.chat_history = []

# User input
user_input = st.text_input("You:", key="text_input_3")

if user_input:
    query = user_input.strip().lower()

    # 🧮 Math expression
    if re.match(r'^[\d\s\+\-\*\/\(\)]+$', query):
        try:
            answer = f"🧮 The answer is: {eval(query)}"
        except Exception:
            answer = "⚠ Sorry, I couldn't calculate that."

    # 📅 Date
    elif query in ["date", "today date", "what is today date"]:
        answer = f"📅 Today is {datetime.now().strftime('%d %B %Y')}"

    # 📆 Day
    elif query in ["day", "today day", "what day is today"]:
        answer = f"📆 Today is {datetime.now().strftime('%A')}"

    # ⏰ Time
    elif query in ["time", "current time", "time now"]:
        answer = f"⏰ Current time is {datetime.now().strftime('%I:%M %p')}"

    # 📚 Knowledge base answers
    elif query in knowledge_base:
        answer = knowledge_base[query]

    # 🤖 AI answers random questions
    else:
        answer = answer_random_question(user_input)

    # Save chat
    st.session_state.chat_history.append(("You", user_input))
    st.session_state.chat_history.append(("Bot", answer))

# Display chat history
for sender, msg in st.session_state.chat_history:
    if sender == "You":
        st.markdown(f"* 🧑 You: {msg}")
    else:
        st.markdown(f"🤖 Bot: *{msg}*")