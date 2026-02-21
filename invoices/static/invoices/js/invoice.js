document.addEventListener("DOMContentLoaded", function () {

    const addBtn = document.getElementById("add-item");
    const table = document.getElementById("item-table");
    const totalForms = document.getElementById("id_items-TOTAL_FORMS");

    addBtn.addEventListener("click", function () {
        let formCount = parseInt(totalForms.value);
        let newRow = table.querySelector(".item-form").cloneNode(true);

        newRow.innerHTML = newRow.innerHTML.replace(/items-0/g, `items-${formCount}`);
        table.appendChild(newRow);

        totalForms.value = formCount + 1;
    });

    table.addEventListener("click", function (e) {
        if (e.target.classList.contains("remove-btn")) {
            e.target.closest("tr").remove();
            calculateGrandTotal();
        }
    });

    table.addEventListener("input", function () {
        calculateGrandTotal();
    });

    function calculateGrandTotal() {
        let grandTotal = 0;
        document.querySelectorAll(".item-form").forEach(function (row) {
            let qty = row.querySelector("input[name$='quantity']").value || 0;
            let price = row.querySelector("input[name$='price']").value || 0;
            let total = qty * price;

            row.querySelector(".line-total").innerText = total;
            grandTotal += total;
        });

        document.getElementById("grand-total").innerText = grandTotal;
    }

});