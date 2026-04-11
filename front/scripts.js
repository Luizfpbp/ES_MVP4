const getList = async () => {
  fetch("http://127.0.0.1:5000/predicts")
    .then((res) => res.json())
    .then((data) => {
      data.forEach((item) => insertList(item.input, item.prediction, item.id));
    });
};

const clearTable = () => {
  const table = document.getElementById("myTable");
  while (table.rows.length > 1) {
    table.deleteRow(1);
  }
};

const refreshList = async () => {
  clearTable();
  await getList();
};

document.addEventListener("DOMContentLoaded", getList);

const postItem = async (data) => {
  return fetch("http://127.0.0.1:5000/predict", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ data: data }),
  }).then((res) => res.json());
};

const deleteItem = (id) => {
  fetch(`http://127.0.0.1:5000/predicts/${id}`, {
    method: "DELETE",
  });
};

const newItem = async (event) => {
  event.preventDefault();

  const chestPain = document.getElementById("chestPain").value;
  const thal = document.getElementById("thal").value;

  const data = {
    Age: Number(newAge.value),
    Sex: Number(newSex.value),
    RestBP: Number(newRestBP.value),
    Chol: Number(newChol.value),
    Fbs: Number(newFbs.value),
    RestECG: Number(newRestECG.value),
    MaxHR: Number(newMaxHR.value),
    ExAng: Number(newExAng.value),
    Oldpeak: Number(newOldpeak.value),
    Slope: Number(newSlope.value),
    Ca: Number(newCa.value),

    ChestPain_nonanginal: chestPain === "nonanginal" ? 1 : 0,
    ChestPain_nontypical: chestPain === "nontypical" ? 1 : 0,
    ChestPain_typical: chestPain === "typical" ? 1 : 0,

    Thal_normal: thal === "normal" ? 1 : 0,
    Thal_reversable: thal === "reversable" ? 1 : 0,
  };

  try {
    const result = await postItem(data);

    await refreshList();

    const msg = result.prediction === 1 ? "⚠️ DOENÇA CARDÍACA" : "✅ SAUDÁVEL";

    alert(msg);
  } catch {
    alert("Erro ao prever");
  }
};

const insertList = (input, prediction, id) => {
  const table = document.getElementById("myTable");
  const row = table.insertRow();

  row.insertCell(0).innerText = input.Age;
  row.insertCell(1).innerText = input.Sex;
  row.insertCell(2).innerText = input.Chol;

  const diag = row.insertCell(3);
  diag.innerText = prediction === 1 ? "DOENÇA" : "OK";

  const del = row.insertCell(4);
  const btn = document.createElement("button");
  btn.innerText = "X";

  btn.onclick = () => {
    deleteItem(id);
    row.remove();
  };

  del.appendChild(btn);
};
