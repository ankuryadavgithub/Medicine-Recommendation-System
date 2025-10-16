// 🌗 Dark/Light Mode Toggle
document.getElementById("toggleMode").addEventListener("click", () => {
    document.body.classList.toggle("light-mode");
    localStorage.setItem("mode", document.body.classList.contains("light-mode") ? "light" : "dark");
});

// Load Mode Preference
if (localStorage.getItem("mode") === "light") {
    document.body.classList.add("light-mode");

}
// 🌗 Open & Close Chatbot (Dark Mode Compatible)
document.getElementById("chatbotToggle").addEventListener("click", () => {
document.getElementById("chatbotWindow").style.display = "flex";
});

document.getElementById("closeChatbot").addEventListener("click", () => {
document.getElementById("chatbotWindow").style.display = "none";
});

// 📩 Send Message to Chatbot
document.getElementById("sendMessage").addEventListener("click", sendMessage);
document.getElementById("userInput").addEventListener("keypress", function (e) {
if (e.key === "Enter") sendMessage();
});

function sendMessage() {
let userText = document.getElementById("userInput").value.trim();
if (userText === "") return;

let chatBody = document.getElementById("chatMessages");

// 📌 Append User Message
let userMessage = document.createElement("p");
userMessage.className = "chatbot-message user";
userMessage.innerText = userText;
chatBody.appendChild(userMessage);

// 📌 Show "Thinking..." Message While Waiting
let loadingMessage = document.createElement("p");
loadingMessage.className = "chatbot-message bot";
loadingMessage.innerText = "Thinking...";
chatBody.appendChild(loadingMessage);

// 🧹 Clear Input Field
document.getElementById("userInput").value = "";

// 🔥 Send Data to Backend (Flask + OpenAI)
fetch("/chatbot", {
method: "POST",
headers: { "Content-Type": "application/json" },
body: JSON.stringify({ message: userText }),
})
.then(response => response.json())
.then(data => {
chatBody.removeChild(loadingMessage); // ❌ Remove "Thinking..." message

let botMessage = document.createElement("p");
botMessage.className = "chatbot-message bot";
botMessage.innerText = data.response || "Sorry, I couldn't understand that.";
chatBody.appendChild(botMessage);

chatBody.scrollTop = chatBody.scrollHeight; // 🔄 Auto-scroll to latest message
})
.catch(error => {
console.error("Error:", error);
chatBody.removeChild(loadingMessage); // ❌ Remove "Thinking..." message
let errorMessage = document.createElement("p");
errorMessage.className = "chatbot-message bot";
errorMessage.innerText = "Error connecting to AI. Please try again.";
chatBody.appendChild(errorMessage);
});
}
