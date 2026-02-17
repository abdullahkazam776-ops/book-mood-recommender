async function getRecommendation() {

    const mood = document.getElementById("mood").value;
    const genre = document.getElementById("genre").value;
    const length = document.getElementById("length").value;
    const depth = document.getElementById("depth").value;

    const resultDiv = document.getElementById("result");
    resultDiv.innerHTML = "⏳ Finding perfect book for you...";

    try {
        const response = await fetch("/recommend", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ mood, genre, length, depth })
        });

        const data = await response.json();

        if (data.recommendation) {
            resultDiv.innerText = data.recommendation;
        } else if (data.error) {
            resultDiv.innerText = "Error: " + data.error;
        } else {
            resultDiv.innerText = "No response.";
        }

    } catch (error) {
        resultDiv.innerText = "Server error!";
        console.error(error);
    }
}
