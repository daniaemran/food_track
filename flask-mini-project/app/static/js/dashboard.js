document.addEventListener("DOMContentLoaded", async () => {

    try {

        const response = await fetch("/dashboard-data");

        const data = await response.json();

        document.getElementById("total-dishes").textContent =
            data.total_dishes;

        document.getElementById("total-spent").textContent =
            `Rs. ${data.total_spent}`;

        document.getElementById("most-visited-location").textContent =
            data.most_visited_location || "No Data";

        const tableBody =
            document.getElementById("top-dishes-body");

        tableBody.innerHTML = "";

        data.top_dishes.forEach((dish) => {

            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${dish.dish_name}</td>
                <td>${dish.location}</td>
                <td>${dish.rating}</td>
            `;

            tableBody.appendChild(row);

        });

    }

    catch(error) {

        console.error("Dashboard Error:", error);

    }

});