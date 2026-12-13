"use strict";

const search = document.querySelector("#search");
const cards = [...document.querySelectorAll("[data-project]")];
const count = document.querySelector("#count");
const empty = document.querySelector("#empty");
const prompt = document.querySelector("#prompt");
const tokens = document.querySelector("#tokens");

function filter() {
  const query = search.value.trim().toLowerCase();
  let visible = 0;
  for (const card of cards) {
    card.hidden = !card.textContent.toLowerCase().includes(query);
    if (!card.hidden) visible++;
  }
  count.textContent = visible + (visible === 1 ? " project" : " projects");
  empty.hidden = visible !== 0;
}

function estimate() {
  const total = Math.ceil([...prompt.value].length / 4);
  tokens.textContent = total + (total === 1 ? " estimated token" : " estimated tokens");
}

search.addEventListener("input", filter);
prompt.addEventListener("input", estimate);
filter();
estimate();
