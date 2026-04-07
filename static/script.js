async function playGame(choice) {
    try {
        const response = await fetch("/play", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ user_choice: choice })
        });

        const data = await response.json();

        const emojis = {
            "rock": "🪨",
            "paper": "📄",
            "scissors": "✂️"
        };

        // Show the result box
        document.getElementById("result-box").style.display = "block";

        // Update UI
        document.getElementById("user-choice").innerText = emojis[data.user_choice] || data.user_choice;
        document.getElementById("computer-choice").innerText = emojis[data.computer_choice] || data.computer_choice;

        // Result text
        let resultText = "";
        if (data.result === "win") {
            resultText = "🎉 You Win!";
        } else if (data.result === "lose") {
            resultText = "😢 You Lose!";
        } else {
            resultText = "🤝 It's a Tie!";
        }

        document.getElementById("result").innerText = resultText;

        // Update scores
        document.getElementById("user-score").innerText = data.scores.user_score;
        document.getElementById("computer-score").innerText = data.scores.computer_score;

    } catch (error) {
        alert("Error connecting to server");
    }
}


async function resetScore() {
    await fetch("/reset", {
        method: "POST"
    });

    document.getElementById("user-score").innerText = 0;
    document.getElementById("computer-score").innerText = 0;
    
    document.getElementById("result-box").style.display = "none";
}