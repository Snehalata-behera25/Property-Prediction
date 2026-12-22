console.log("EstateIQ JavaScript is working!");
const form = document.getElementById("predictionForm");
const result = document.getElementById("result");

form.addEventListener("submit", async function(event) {

    // Prevent automatic page refresh
    event.preventDefault();
    console.log("Form submission intercepted!");

    const property = {
        area: Number(document.getElementById("area").value),
        bedrooms: Number(document.getElementById("bedrooms").value),
        bathrooms: Number(document.getElementById("bathrooms").value),
        age: Number(document.getElementById("age").value)
    };

    result.innerText = "Predicting property price...";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(property)
        });

        if (!response.ok) {
            throw new Error("Prediction failed");
        }

        const data = await response.json();

        result.innerText =
            "Estimated Property Price: ₹" +
            data.predicted_price + " lakh";

    } catch (error) {
        console.error(error);
        result.innerText = "Error connecting to prediction server.";
    }
});