const colourSelect = document.getElementById("colour");
const sizeSelect = document.getElementById("size");

const priceElement = document.getElementById("variant-price");
const stockElement = document.getElementById("variant-stock");

const quantityInput = document.getElementById("quantity");
const variantInput = document.getElementById("variant-id");

const cartButton = document.getElementById("cart-btn");


function populateSizes() {

    const selectedColour = colourSelect.value;

    sizeSelect.innerHTML = "";

    const filtered = variants.filter(v =>

        v.color === selectedColour

    );

    filtered.forEach(v => {

        const option = document.createElement("option");

        option.value = v.id;

        option.textContent = v.size;

        sizeSelect.appendChild(option);

    });

    updateVariant();

}


function updateVariant() {

    const variant = variants.find(v =>

        v.id == sizeSelect.value

    );

    if (!variant)
        return;

    variantInput.value = variant.id;

    priceElement.innerHTML = "₹" + Number(variant.price).toFixed(2);

    if (variant.stock > 0) {

        stockElement.className = "badge bg-success";

        stockElement.innerHTML =
            "In Stock (" + variant.stock + ")";

        quantityInput.max = variant.stock;

        quantityInput.disabled = false;

        cartButton.disabled = false;

    }
    else {

        stockElement.className = "badge bg-danger";

        stockElement.innerHTML =
            "Out of Stock";

        quantityInput.value = 1;

        quantityInput.disabled = true;

        cartButton.disabled = true;

    }

}


colourSelect.addEventListener(

    "change",

    populateSizes

);

sizeSelect.addEventListener(

    "change",

    updateVariant

);


populateSizes();