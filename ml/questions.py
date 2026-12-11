"""
Labelled TRAINING questions for the answerability classifier.

label 1 = the document contains the answer  -> DocuLens should answer
label 0 = the document does not contain it -> DocuLens should refuse

Every answerable question has an "evidence" phrase that must appear in the document,
and every near-miss question has an "absent" phrase that must NOT appear in it.
ml/check_labels.py checks both against the real text in the database.

The 31 questions in tests/evaluation.py and tests/evaluation_resume.py are NOT here:
they are kept apart as the final held-out test set.
"""

FERN = "Fernhollow_Product_Handbook_v2.pdf"
LUMEN = "LumenBay_Makerspace_Handbook.pdf"
CLOUD = "Cloud_Computing_Cheat_Sheet.pdf"
AIGUIDE = "AI_Problem_Solving_Exam_Study_Guide.pdf"
NUMPY = "numpy-user.pdf"

# (question, source, evidence phrase that must be in the document)
ANSWERABLE = [
    # Fernhollow product handbook
    ("When was Fernhollow Robotics founded?", FERN, "founded in 2021"),
    ("How many employees does Fernhollow have?", FERN, "140 employees"),
    ("Where is Fernhollow Robotics based?", FERN, "Columbus"),
    ("What is Halvard?", FERN, "Halvard"),
    ("What is the codename for the box packing robot?", FERN, "Tessaly"),
    ("What does Marrowby refer to?", FERN, "Marrowby"),
    ("What is Pellucid?", FERN, "Pellucid"),
    ("Which codename is used for the delivery route planner?", FERN, "Quillon"),
    ("How many items per hour can the picking arm handle?", FERN, "1,200 items"),
    ("How heavy an object can the picking arm lift?", FERN, "8 kilograms"),
    ("How much does it cost to lease the picking arm?", FERN, "1,500 per month"),
    ("What is the picking arm's main weakness?", FERN, "clear plastic"),
    ("How many boxes per hour does the packing robot pack?", FERN, "650 boxes"),
    ("By how much did the packing robot reduce packing material?", FERN, "22%"),
    ("How many box sizes can the packing robot choose from?", FERN, "14 standard box"),
    ("How long can the drone fly on one charge?", FERN, "25 minutes"),
    ("How accurate were the drone's stock counts?", FERN, "99.2%"),
    ("How much is the drone subscription?", FERN, "$900 per month"),
    ("How far in advance can battery failures be predicted?", FERN, "14 days"),
    ("How often does the battery software read the batteries?", FERN, "every five minutes"),
    ("Does the battery monitoring software cost extra?", FERN, "included free"),
    ("What does the support assistant do when it is not confident?", FERN, "does not guess"),
    ("How fast do customers now get a first reply?", FERN, "40 minutes"),
    ("What share of conversations does the support assistant resolve?", FERN, "70%"),
    ("When will the route planner fully launch?", FERN, "January 2027"),
    ("How much did the route planner reduce travel distance?", FERN, "18%"),
    ("Who are Fernhollow's customers?", FERN, "online retailers"),
    ("When did the packing robot launch?", FERN, "June 2026"),
    ("Why do smaller boxes matter?", FERN, "lower shipping costs"),
    ("Where was the picking arm trialled?", FERN, "Dayton"),

    # LumenBay makerspace handbook
    ("When is the makerspace open at weekends?", LUMEN, "9 am to 6 pm"),
    ("When did Lumen Bay Makerspace open?", LUMEN, "2019"),
    ("How many members does the makerspace have?", LUMEN, "400 members"),
    ("How much is a standard membership?", LUMEN, "35 dollars"),
    ("How many people does a family membership cover?", LUMEN, "up to four people"),
    ("Who runs the woodshop?", LUMEN, "Priya Raman"),
    ("Who manages the electronics lab?", LUMEN, "Daniel Okafor"),
    ("When is the electronics lab open?", LUMEN, "Tuesday, Wednesday and Thursday"),
    ("How long can I book the laser cutter for?", LUMEN, "two hours"),
    ("How much does 3D printing cost?", LUMEN, "10 cents per gram"),
    ("How long is the laser safety session?", LUMEN, "laser safety session"),
    ("How much do classes cost for non-members?", LUMEN, "25 dollars"),
    ("How many people can join one class?", LUMEN, "eight people"),
    ("How many solar benches were installed?", LUMEN, "six solar-powered"),
    ("How was Project Brambleton funded?", LUMEN, "12,000-dollar grant"),
    ("What is Quorvex written in?", LUMEN, "Python with Flask"),
    ("How many tools did Quorvex lend in 2025?", LUMEN, "1,240"),
    ("When does the Repair Café happen?", LUMEN, "first Saturday"),
    ("How many items did the Repair Café fix last year?", LUMEN, "870"),
    ("How much does it cost to replace a lost key card?", LUMEN, "5 dollars"),
    ("Do I have to wear safety glasses?", LUMEN, "Safety glasses"),
    ("Can I use a power tool on my own?", LUMEN, "Never use a power tool alone"),
    # harder, everyday wording (the fixed 0.10 rule refuses several of these)
    ("Where can I charge my phone outside?", LUMEN, "USB ports"),
    ("What happens if I lose my card?", LUMEN, "Lost key cards"),
    ("Who is Priya?", LUMEN, "Priya"),
    ("Who is Okafor?", LUMEN, "Okafor"),
    ("Can my grandma get a cheaper membership?", LUMEN, "over 65"),
    ("Can I fix my toaster here?", LUMEN, "toasters"),

    # Cloud computing cheat sheet
    ("What are NIST's five essential characteristics of cloud computing?", CLOUD, "Measured service"),
    ("What is the difference between CapEx and OpEx?", CLOUD, "CapEx"),
    ("What is horizontal scaling?", CLOUD, "Horizontal scaling"),
    ("What is the CAP theorem?", CLOUD, "CAP Theorem"),
    ("Give an example of a PaaS provider.", CLOUD, "Heroku"),
    ("What is vendor lock-in?", CLOUD, "Vendor lock-in"),
    ("What are the stages of MapReduce?", CLOUD, "Shuffle"),
    ("What is the difference between replication and partitioning?", CLOUD, "sharding"),
    ("What is a hybrid cloud?", CLOUD, "Hybrid cloud"),
    ("What does the Raft algorithm do?", CLOUD, "Raft"),
    ("What is resource pooling?", CLOUD, "Resource pooling"),
    ("Who secures the physical data center?", CLOUD, "physical data center"),
    ("Is Gmail IaaS, PaaS or SaaS?", CLOUD, "Gmail"),
    ("What is data parallelism?", CLOUD, "Data parallelism"),
    ("What is multi-cloud?", CLOUD, "Multi-cloud"),
    ("What is a peer-to-peer architecture?", CLOUD, "Peer-to-peer"),
    ("Which cloud provider is the market leader?", CLOUD, "market leader"),
    ("How can you reduce vendor lock-in?", CLOUD, "open standards"),

    # AI problem solving study guide
    ("What does A* use to choose the next node?", AIGUIDE, "g(n) + h(n)"),
    ("What is an admissible heuristic?", AIGUIDE, "never overestimates"),
    ("Which search algorithm uses only h?", AIGUIDE, "Greedy"),
    ("Is depth-first search optimal?", AIGUIDE, "Depth-First"),
    ("Which node does uniform-cost search expand first?", AIGUIDE, "smallest g(n)"),
    ("How does iterative deepening search work?", AIGUIDE, "depth limits"),
    ("What are the parts of a search problem?", AIGUIDE, "Goal test"),
    ("How do you get exactly 1 gallon with the water jugs?", AIGUIDE, "1 gallon"),
    ("What does A* become when h is zero everywhere?", AIGUIDE, "A* becomes UCS"),
    ("Is the sum of admissible heuristics admissible?", AIGUIDE, "Not necessarily admissible"),
    ("Is the max of admissible heuristics admissible?", AIGUIDE, "max(h1,h2,h3)"),
    ("Why is map coloring a constraint satisfaction problem?", AIGUIDE, "Constraint Satisfaction"),
    ("What is the state in the monkey and bananas problem?", AIGUIDE, "monkey position"),
    ("In what order does BFS expand the worksheet graph?", AIGUIDE, "S, A, B, C, D, E, G3"),
    ("What is the most common mistake in search questions?", AIGUIDE, "Most common mistake"),
    ("When is BFS a special case of UCS?", AIGUIDE, "special case of UCS"),

    # NumPy user guide (different from the 20 evaluation questions)
    ("What does np.ones do?", NUMPY, "np.ones"),
    ("How do you sort an array?", NUMPY, "np.sort"),
    ("What is a structured array?", NUMPY, "structured array"),
    ("What does np.where return?", NUMPY, "np.where"),
    ("What is a masked array?", NUMPY, "masked array"),
    ("How do you save an array to a .npy file?", NUMPY, "np.save"),
    ("How do I load data from a text file?", NUMPY, "loadtxt"),
    ("What does default_rng do?", NUMPY, "default_rng"),
    ("What is fancy indexing?", NUMPY, "fancy indexing"),
    ("How do you stack arrays vertically?", NUMPY, "vstack"),
    ("What does np.unique do?", NUMPY, "np.unique"),
    ("What is the difference between dot and matmul?", NUMPY, "matmul"),
    ("How do you flatten an array?", NUMPY, "flatten"),
    ("What does ndim mean?", NUMPY, "ndim"),
    ("How do I swap the byte order of an array?", NUMPY, "byteswap"),
    ("How do you create an identity matrix?", NUMPY, "np.eye"),
    ("How do I compute the mean of an array?", NUMPY, "mean"),
    ("What is slicing?", NUMPY, "slicing"),
    ("What is the NumPy C-API?", NUMPY, "C-API"),
    ("How does NumPy handle integer overflow?", NUMPY, "overflow"),
    ("What are the strides of an array?", NUMPY, "strides"),
    ("How do I use np.newaxis?", NUMPY, "newaxis"),
    ("What does np.histogram do?", NUMPY, "histogram"),
    ("What is datetime64?", NUMPY, "datetime64"),
    ("How do I generate random integers?", NUMPY, "integers"),
    ("How is NumPy different from MATLAB?", NUMPY, "MATLAB"),
    ("What is a record array?", NUMPY, "recarray"),
    ("How do I read a CSV file with genfromtxt?", NUMPY, "genfromtxt"),
    ("What is vectorization?", NUMPY, "vectoriz"),
    ("How do you split an array into several parts?", NUMPY, "split"),
]

# (question, source, phrase that must NOT appear in the document)
NEAR_MISS = [
    ("Who is the CEO of Fernhollow Robotics?", FERN, "CEO"),
    ("What was Fernhollow's revenue in 2025?", FERN, "revenue"),
    ("Does Fernhollow have an office in Germany?", FERN, "Germany"),
    ("What warranty comes with the picking arm?", FERN, "warranty"),
    ("How many patents does Fernhollow hold?", FERN, "patent"),
    ("Who invested in Fernhollow Robotics?", FERN, "invest"),
    ("What programming language is the route planner written in?", FERN, "Python"),
    ("What is the drone's top speed in km per hour?", FERN, "km"),
    ("What is Fernhollow's parental leave policy?", FERN, "parental"),
    ("Is Fernhollow listed on the stock market?", FERN, "stock market"),

    ("What is the makerspace Wi-Fi password?", LUMEN, "Wi-Fi"),
    ("Is there parking at the makerspace?", LUMEN, "parking"),
    ("Who founded Lumen Bay Makerspace?", LUMEN, "founded"),
    ("Does the makerspace have a CNC router?", LUMEN, "CNC"),
    ("How much does a welding class cost?", LUMEN, "weld"),
    ("What is the makerspace's annual budget?", LUMEN, "budget"),
    ("Can I bring my dog to the makerspace?", LUMEN, "dog"),
    ("What is Daniel Okafor's phone number?", LUMEN, "phone number"),
    ("Does the makerspace offer pottery classes?", LUMEN, "pottery"),
    ("Who is the treasurer of the makerspace?", LUMEN, "treasurer"),

    ("What is serverless computing?", CLOUD, "serverless"),
    ("How much does an EC2 instance cost per hour?", CLOUD, "per hour"),
    ("How does Kubernetes autoscaling work?", CLOUD, "autoscal"),
    ("What is edge computing?", CLOUD, "edge computing"),
    ("What is a virtual private cloud?", CLOUD, "VPC"),
    ("Explain Byzantine fault tolerance.", CLOUD, "Byzantine"),
    ("What is a content delivery network?", CLOUD, "CDN"),
    ("How does AWS Lambda pricing work?", CLOUD, "Lambda"),
    ("What is infrastructure as code with Terraform?", CLOUD, "Terraform"),

    ("How does minimax search work?", AIGUIDE, "minimax"),
    ("What is alpha-beta pruning?", AIGUIDE, "alpha-beta"),
    ("How does simulated annealing work?", AIGUIDE, "annealing"),
    ("What is a genetic algorithm?", AIGUIDE, "genetic"),
    ("How does bidirectional search work?", AIGUIDE, "bidirectional"),
    ("What is hill climbing search?", AIGUIDE, "hill climbing"),
    ("What is the big-O time complexity of A*?", AIGUIDE, "big-O"),
    ("How does Monte Carlo tree search work?", AIGUIDE, "Monte Carlo"),
    ("What is a Bayesian network?", AIGUIDE, "Bayesian"),

    ("Who won the NumPy hackathon in 2022?", NUMPY, "hackathon"),
    ("What is NumPy's stock ticker symbol?", NUMPY, "ticker"),
    ("What is the name of the NumPy mascot?", NUMPY, "mascot"),
    ("What is the NumPy project's annual budget?", NUMPY, "annual budget"),
    ("How many people work at NumPy headquarters?", NUMPY, "headquarters"),
]

# General questions that no document here answers. Each is asked against two documents.
OFF_TOPIC = [
    "What is the capital of Japan?", "What is the weather in Paris today?",
    "How do I bake sourdough bread?", "Who won the 2018 World Cup?",
    "How tall is Mount Everest?", "What are the best shows on Netflix?",
    "How do you say hello in Spanish?", "What is the price of Bitcoin?",
    "How do I fix a flat bicycle tire?", "What is a good lasagna recipe?",
    "Who wrote Hamlet?", "What time is it in Tokyo?",
    "How many calories are in a banana?", "How do I learn to play guitar?",
    "What is the population of India?", "When is the next solar eclipse?",
    "How do I file my taxes?", "What is the speed of light?",
    "Who painted the Mona Lisa?", "Which laptop should I buy?",
    "How do vaccines work?", "What is a good name for a cat?",
    "How do I start meditating?", "What are the rules of chess?",
    "Who is the president of France?", "How far away is the Moon?",
    "How do I grow tomatoes?", "What are the symptoms of the flu?",
    "At what temperature does water boil?", "How do I tie a tie?",
]
OFF_TOPIC_SOURCES = [FERN, LUMEN, CLOUD, AIGUIDE, NUMPY]


def training_set():
    rows = [dict(question=q, source=s, label=1, kind="answerable", phrase=e) for q, s, e in ANSWERABLE]
    rows += [dict(question=q, source=s, label=0, kind="near_miss", phrase=a) for q, s, a in NEAR_MISS]
    for i, q in enumerate(OFF_TOPIC):
        for k in (0, 2):   # two different documents per question, spread evenly
            s = OFF_TOPIC_SOURCES[(i + k) % len(OFF_TOPIC_SOURCES)]
            rows.append(dict(question=q, source=s, label=0, kind="off_topic", phrase=None))
    return rows


# Held-out FINAL TEST: the existing evaluation questions (never used for training)
RESUME = "Nirmala_Sharma_Resume_SoftwareEngineering.pdf"
TEST_NUMPY = [
    ("What is a NumPy array?", 1), ("How is a NumPy array different from a Python list?", 1),
    ("What does the shape attribute of an array represent?", 1), ("What is broadcasting in NumPy?", 1),
    ("What function creates an array filled with zeros?", 1), ("What is the dtype of a NumPy array?", 1),
    ("What does np.reshape do?", 1), ("What is a universal function (ufunc) in NumPy?", 1),
    ("What is the difference between copy and view in NumPy?", 1), ("How do you index a 2D NumPy array?", 1),
    ("What does np.linspace do?", 1), ("What is axis in NumPy operations?", 1),
    ("What does np.concatenate do?", 1), ("What is the purpose of np.arange?", 1),
    ("What does the transpose operation do to an array?", 1),
    ("What is the weather in New York today?", 0), ("Who is the current president of the United States?", 0),
    ("What is the capital of France?", 0), ("How do I make pasta?", 0), ("What is the stock price of Apple?", 0),
]
TEST_RESUME = [
    ("What did Nirmala contribute to Center Randomize?", 1), ("What is Ghost charges?", 1),
    ("What is LogSignals?", 1), ("What accuracy did Digit Detective achieve?", 1),
    ("How many JUnit tests does LogSignals have?", 1), ("How many pytest tests does Ghost Charges have?", 1),
    ("Which projects use FastAPI?", 1), ("Which certifications does Nirmala have?", 1),
    ("which programming languages does Nirmala know?", 1),
    ("What is Nirmala's salary expectation?", 0), ("What is Nirmala's favorite movie?", 0),
]


def test_set():
    rows = [dict(question=q, source=NUMPY, label=l, kind="test_numpy") for q, l in TEST_NUMPY]
    rows += [dict(question=q, source=RESUME, label=l, kind="test_resume") for q, l in TEST_RESUME]
    return rows
