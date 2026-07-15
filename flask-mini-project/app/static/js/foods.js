const form = document.getElementById("food-form");

const foodId = document.getElementById("food-id");

const dishName = document.getElementById("dish-name");

const price = document.getElementById("price");

const rating = document.getElementById("rating");

const spiceLevel =
    document.getElementById("spice-level");

const locationInput =
    document.getElementById("location");

const tableBody =
    document.getElementById("foods-table-body");


// Load Foods

document.addEventListener(
    "DOMContentLoaded",
    loadFoods
);


// CREATE / UPDATE

form.addEventListener(
    "submit",
    async (e) => {

        e.preventDefault();

        const payload = {

            dish_name: dishName.value,

            price: price.value,

            rating: rating.value,

            spice_level: spiceLevel.value,

            location: locationInput.value

        };

        let url = "/foods";

        let method = "POST";

        if (foodId.value) {

            url = `/foods/${foodId.value}`;

            method = "PUT";

        }

        await fetch(url, {

            method,

            headers: {
                "Content-Type":
                    "application/json"
            },

            body:
                JSON.stringify(payload)

        });

        form.reset();

        foodId.value = "";

        loadFoods();

    }
);


// READ

async function loadFoods() {

    const response =
        await fetch("/foods");

    const foods =
        await response.json();

    tableBody.innerHTML = "";

    foods.forEach(food => {

        const row =
            document.createElement("tr");

        row.innerHTML = `

            <td>${food.dish_name}</td>

            <td>${food.price}</td>

            <td>${food.rating}</td>

            <td>${food.spice_level}</td>

            <td>${food.location}</td>

            <td>

                <button
                    onclick="editFood(${food.id})">
                    Edit
                </button>

                <button
                    onclick="deleteFood(${food.id})">
                    Delete
                </button>

            </td>

        `;

        tableBody.appendChild(row);

    });

}


// DELETE

async function deleteFood(id) {

    await fetch(`/foods/${id}`, {

        method: "DELETE"

    });

    loadFoods();

}


// EDIT

async function editFood(id) {

    const response =
        await fetch(`/foods/${id}`);

    const food =
        await response.json();

    foodId.value = food.id;

    dishName.value =
        food.dish_name;

    price.value =
        food.price;

    rating.value =
        food.rating;

    spiceLevel.value =
        food.spice_level;

    locationInput.value =
        food.location;

}