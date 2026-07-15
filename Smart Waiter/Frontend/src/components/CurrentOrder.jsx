// ----------------------------------------------------------
// Current Order Component
// ----------------------------------------------------------
//
// Displays the customer's current order.
//
// Props
// -----
// order
//      The current customer order.
//
// total
//      Total price of the order.
//
function CurrentOrder({ order, total, completeOrder}) {

    return (

        <>

            <h2>Current Order</h2>

            {!order && <p>Creating order...</p>}

            {order && order.items.length === 0 && (
                <p>No items added yet.</p>
            )}

            {order &&
                order.items.map((item) => (

                    <div key={item.id}>

                        <p>

                            {item.menu_item.name}

                            {" × "}

                            {item.quantity}

                            {" — €"}

                            {(item.quantity * item.menu_item.price).toFixed(2)}

                        </p>

                    </div>

                ))
            }

            {order && (
                <>
                <h3>

                    Total: €{total.toFixed(2)}

                </h3>
                
                {order.items.length > 0 && (
                    <button onClick={completeOrder}>
                    Complete Order
                    </button>
                    )}
                </>
                )

            }

        </>

    );

}

export default CurrentOrder;