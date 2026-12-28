const questions = [
    {
        question: "What is phishing?",
        answers: [
            "A computer hardware failure",
            "A cyberattack that tricks people into revealing sensitive information",
            "A method of updating software",
            "A type of computer programming"
        ],
        correct: 1,
        explanation: "Phishing uses deception to steal information or compromise accounts."
    },
    {
        question: "Which is a common warning sign of phishing?",
        answers: [
            "A familiar sender with a verified address",
            "An unexpected urgent message requesting your password",
            "A routine software update",
            "A message from a known contact that you verified"
        ],
        correct: 1,
        explanation: "Urgent requests for passwords or sensitive information are suspicious."
    },
    {
        question: "What should you do before clicking an unfamiliar link?",
        answers: [
            "Click immediately",
            "Forward it to everyone",
            "Inspect the destination and verify the sender",
            "Enter your password"
        ],
        correct: 2,
        explanation: "Always verify unfamiliar links and their senders before interacting."
    },
    {
        question: "What does MFA stand for?",
        answers: [
            "Multiple File Access",
            "Multi-Factor Authentication",
            "Managed Firewall Application",
            "Main File Administration"
        ],
        correct: 1,
        explanation: "MFA adds extra verification steps to protect accounts."
    },
    {
        question: "What is smishing?",
        answers: [
            "Phishing through text messages",
            "Phishing through voice calls",
            "A computer virus",
            "A network configuration method"
        ],
        correct: 0,
        explanation: "Smishing is phishing conducted through SMS or text messages."
    },
    {
        question: "What should you do if you receive a suspicious attachment?",
        answers: [
            "Open it immediately",
            "Download it to check",
            "Forward it to friends",
            "Avoid opening it and report the message"
        ],
        correct: 3,
        explanation: "Unexpected attachments may contain malware or lead to compromise."
    },
    {
        question: "What is spear phishing?",
        answers: [
            "An attack targeting specific individuals or organizations",
            "A type of firewall",
            "A secure email protocol",
            "A password management system"
        ],
        correct: 0,
        explanation: "Spear phishing is a targeted phishing attack."
    },
    {
        question: "What should you do if you accidentally enter your password on a phishing website?",
        answers: [
            "Ignore the situation",
            "Change the password immediately using the official website and report the incident",
            "Share the password with a friend",
            "Continue using the suspicious website"
        ],
        correct: 1,
        explanation: "Change compromised credentials immediately, secure related accounts and report the incident."
    }
];

let currentQuestion = 0;
let score = 0;
let answered = false;

const questionElement = document.getElementById("question");
const answersElement = document.getElementById("answers");
const feedbackElement = document.getElementById("feedback");
const nextButton = document.getElementById("next-btn");
const scoreElement = document.getElementById("score");

function loadQuestion() {
    answered = false;

    const current = questions[currentQuestion];

    questionElement.textContent =
        `Question ${currentQuestion + 1} of ${questions.length}: ${current.question}`;

    answersElement.innerHTML = "";
    feedbackElement.textContent = "";
    scoreElement.textContent = "";

    nextButton.style.display = "none";

    current.answers.forEach((answer, index) => {
        const button = document.createElement("button");

        button.textContent = answer;

        button.addEventListener("click", () => {
            selectAnswer(index, button);
        });

        answersElement.appendChild(button);
    });
}

function selectAnswer(selectedIndex, selectedButton) {
    if (answered) return;

    answered = true;

    const correctIndex = questions[currentQuestion].correct;
    const buttons = answersElement.querySelectorAll("button");

    buttons.forEach((button, index) => {
        button.disabled = true;

        if (index === correctIndex) {
            button.style.border = "2px solid #20c997";
        }
    });

    if (selectedIndex === correctIndex) {
        score++;
        feedbackElement.textContent = "Correct! " + questions[currentQuestion].explanation;
        feedbackElement.style.color = "#20c997";
    } else {
        selectedButton.style.border = "2px solid #e74c3c";

        feedbackElement.textContent =
            "Incorrect. " + questions[currentQuestion].explanation;

        feedbackElement.style.color = "#ff8b80";
    }

    nextButton.style.display = "inline-block";

    nextButton.textContent =
        currentQuestion === questions.length - 1
            ? "View Final Score"
            : "Next Question";
}

function nextQuestion() {
    if (!answered) return;

    currentQuestion++;

    if (currentQuestion < questions.length) {
        loadQuestion();
    } else {
        showResults();
    }
}

function showResults() {
    questionElement.textContent = "Quiz Completed!";

    answersElement.innerHTML = "";

    feedbackElement.textContent =
        "You scored " + score + " out of " + questions.length + ".";

    feedbackElement.style.color = "#20c997";

    const percentage = Math.round((score / questions.length) * 100);

    scoreElement.textContent =
        "Your final score: " + percentage + "%";

    nextButton.textContent = "Restart Quiz";

    nextButton.style.display = "inline-block";

    nextButton.onclick = restartQuiz;
}

function restartQuiz() {
    currentQuestion = 0;
    score = 0;

    nextButton.onclick = nextQuestion;

    loadQuestion();
}

loadQuestion();