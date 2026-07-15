// ----------------------------------------------------------
// Menu Component
// ----------------------------------------------------------
//
// Displays all available menu items.
//
// Props
// -----
// menu
//      List of menu items.
//
// addToOrder()
//      Function called when the customer clicks
//      "Add to Order".
//
function Menu({
  menu,
  order,
  addToOrder,
  experimentVariant,
}) {
  function getQuantity(menuItemId) {
    if (!order) {
      return 0;
    }

    const selectedItem = order.items.find(
      (orderItem) => orderItem.menu_item_id === menuItemId
    );

    return selectedItem ? selectedItem.quantity : 0;
  }

  return (
    <>
      <h2>Menu</h2>

      {menu.map((item) => {
        const quantity = getQuantity(item.id);

        return (
          <div key={item.id}>
            <h3>{item.name}</h3>
            <p>Category: {item.category}</p>
            <p>€{item.price}</p>

            {experimentVariant === "A" ? (
              <button onClick={() => addToOrder(item.id)}>
                Add to Order
              </button>
            ) : quantity === 0 ? (
              <button onClick={() => addToOrder(item.id)}>
                + Add
              </button>
            ) : (
              <div>
                <button type="button">−</button>
                <strong>{quantity}</strong>
                <button
                  type="button"
                  onClick={() => addToOrder(item.id)}
                >
                  +
                </button>
              </div>
            )}
          </div>
        );
      })}
    </>
  );
}

export default Menu;
