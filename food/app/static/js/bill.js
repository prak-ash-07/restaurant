document.addEventListener("DOMContentLoaded", loadTables);

function loadTables() {
    fetch('/api/tables/')
        .then(res => res.json())
        .then(data => {
            const select = document.getElementById('tableSelect');
            select.innerHTML = '<option value="">Select Table</option>';

            data.forEach(t => {
                if (t.status === 'occupied' || t.status === 'bill_requested') {
                    select.innerHTML += `
                        <option value="${t.id}">
                            Table ${t.table_number}
                        </option>`;
                }
            });
        });

    document.getElementById('tableSelect')
        .addEventListener('change', loadBill);
}

function loadBill() {
    const tableId = this.value;
    if (!tableId) return;

    fetch(`/api/bill/${tableId}/`)
        .then(res => res.json())
        .then(data => {
            const list = document.getElementById('billItems');
            list.innerHTML = "";

            data.items.forEach(i => {
                list.innerHTML += `
                    <li class="list-group-item d-flex justify-content-between">
                        ${i.menu_name} × ${i.quantity}
                        <span>₹${i.subtotal}</span>
                    </li>`;
            });

            document.getElementById('total').innerText = data.total;
            document.getElementById('tax').innerText = data.tax;
            document.getElementById('grand').innerText = data.grand_total;
        });
}
