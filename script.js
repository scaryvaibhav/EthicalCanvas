function analyze() {
    const name = document.getElementById("name").value;
    const description = document.getElementById("description").value;

    fetch("http://127.0.0.1:5000/analyze", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ name, description })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerText =
            "Analysis for " + data.name + "\n\n" + data.analysis;
    })
    .catch(() => {
        document.getElementById("result").innerText = "Server error.";
    });
}
