import { useEffect, useState } from "react";
import './App.css'
import Menu from "./components/Menu";
import CurrentOrder from "./components/CurrentOrder";
import { getOrderCreationVariant } from "./experiments/orderCreationExperiment";
import { getMenuQuantityExperiment } from "./experiments/menuQuantityExperiment";
import { logExperimentEvent } from "./services/experimentApi";

function App() {
  const [menu, setMenu] = useState([]);
  const [order, setOrder] = useState(null);
  // const [experimentVariant] = useState(() => 
  //   getOrderCreationVariant()
  // );
  // const [experimentVariant] = useState("B");
  const [experiment] = useState(getMenuQuantityExperiment);

  const experimentVariant = experiment.variant;

    useEffect(() => {
    logExperimentEvent({
      visitor_id: experiment.visitorId,
      experiment_name: experiment.experimentName,
      variant: experiment.variant,
      event_name: "experiment_exposed",
      order_id: null,
      menu_item_id: null,
      event_value: null,
    }).catch((error) =>
      console.error("Could not log exposure:", error)
    );
  }, [experiment]);

  useEffect(() => {
  // Retrieve and display the menu for both variants.
  fetch("http://127.0.0.1:8000/menu/")
    .then((response) => response.json())
    .then((data) => setMenu(data))
    .catch((error) =>
      console.error("Error fetching menu:", error)
    );

  // Variant A creates an empty order immediately.
  if (experimentVariant === "A") {
    fetch("http://127.0.0.1:8000/orders/", {
      method: "POST",
    })
      .then((response) => response.json())
      .then((data) => setOrder(data))
      .catch((error) =>
        console.error("Error creating order:", error)
      );
  }
}, [experimentVariant]);

  async function addToOrder(menuItemId) {
    try {
      let currentOrder = order;

      // Variant B reaches this point without an order.
      // Create the order only after the first Add click.
      if (!currentOrder) {
        const createResponse = await fetch(
          "http://127.0.0.1:8000/orders/",
          {
            method: "POST",
          }
        );

        if (!createResponse.ok) {
          throw new Error("Could not create order");
        }

        currentOrder = await createResponse.json();
      }

      // Add the selected menu item to the order.
      const itemResponse = await fetch(
        `http://127.0.0.1:8000/orders/${currentOrder.id}/items`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            menu_item_id: menuItemId,
            quantity: 1,
            allergen_flag: false,
          }),
        }
      );

      if (!itemResponse.ok) {
        throw new Error("Could not add item");
      }

      const updatedOrder = await itemResponse.json();

      await logExperimentEvent({
        visitor_id: experiment.visitorId,
        experiment_name: experiment.experimentName,
        variant: experiment.variant,
        event_name: "item_added",
        order_id: currentOrder.id,
        menu_item_id: menuItemId,
        event_value: 1,

      })

      // Store the complete updated order in React.
      setOrder(updatedOrder);
    } catch (error) {
      console.error("Error adding item:", error);
    }
  }

  async function completeOrder() {
    if (!order) {
      return;
    }

    try {
      await logExperimentEvent({
        visitor_id: experiment.visitorId,
        experiment_name: experiment.experimentName,
        variant: experiment.variant,
        event_name: "order_completed",
        order_id: order.id,
        menu_item_id: null,
        event_value: total,
      });

      // alert("Order completed");
    } catch (error) {
      console.error("Could not complete order:", error);
    }
  }


  const total = order
    ? order.items.reduce(
        (sum, item) => sum + item.quantity * item.menu_item.price,
        0
      )
    : 0;

  return (
    <div style={{ maxWidth: "700px", margin: "40px auto", fontFamily: "Arial" }}>
      <h1>🍽️ Smart Waiter</h1>
      <p>
        <strong>Experiment Variant:</strong> {experimentVariant}
      </p>

      <Menu
        menu={menu}
        order={order}
        addToOrder={addToOrder}
        experimentVariant={experimentVariant}
      />

    <CurrentOrder
        order={order}
        total={total}
        completeOrder={completeOrder}
    />


    </div>
      );
    }

export default App;