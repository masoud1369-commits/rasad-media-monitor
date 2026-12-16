"use strict";

const digits = new Intl.NumberFormat("fa-IR");
const number = value => digits.format(value);
const get = id => document.getElementById(id);

const topics = [
    ["انرژی خورشیدی", 80, [11,15,12,21,18,25,22], "افتتاح نیروگاه خورشیدی در شهر نمونه", "سقف مدارس به پنل خورشیدی مجهز می‌شود"],
    ["حمل‌ونقل شهری", 100, [15,9,14,8,11,7,11], "خط تازهٔ اتوبوس از میدان مرکزی عبور می‌کند", "تغییر زمان حرکت قطارهای شهری"],
    ["اقتصاد دیجیتال", 50, [5,7,12,8,9,16,12], "راه‌اندازی بازار آنلاین صنایع دستی", "کارگاه آشنایی با پرداخت دیجیتال"],
    ["محیط زیست", 65, [7,6,8,8,9,5,9], "طرح تفکیک پسماند در دو محله", "کاشت درخت در حاشیهٔ رودخانه"],
    ["کتاب‌خوانی", 25, [3,4,5,3,7,6,4], "شروع نمایشگاه کتاب در فرهنگسرا", "کتابخانهٔ سیار به روستاها می‌رود"]
].map(([name, previous, days, ...stories]) => {
    const total = days.reduce((sum, count) => sum + count, 0);
    const delta = (total - previous) / previous;
    return {name, previous, days, stories, total, delta};
});
const peak = Math.max(...topics.map(topic => topic.total));
const filters = {all: () => true, up: topic => topic.delta > 0, down: topic => topic.delta < 0};
const percent = new Intl.NumberFormat("fa-IR", {style:"percent",maximumFractionDigits:1});
let filter = "all";
function render(selected) {
    const visible = topics.filter(filters[filter]);
    const active = selected || visible[0];
    for (const key of Object.keys(filters)) get(key).setAttribute("aria-pressed", key === filter);
    get("list").replaceChildren();
    for (const topic of visible) {
        const button = document.createElement("button");
        button.className = "topic" + (topic.delta < 0 ? " fall" : "");
        button.setAttribute("aria-pressed", topic === active);
        button.innerHTML = '<span class="row"><strong>' + topic.name + '</strong><span class="change">' +
            percent.format(topic.delta) + (topic.delta > 0 ? " ↑" : " ↓") + '</span></span><div class="track"><div></div></div>';
        button.querySelector(".track div").style.width = 100 * topic.total / peak + "%";
        button.onclick = () => { render(topic); get("topic").scrollIntoView({block:"nearest"}); };
        get("list").append(button);
    }
    get("topic").textContent = active.name;
    get("change").className = active.delta < 0 ? "pill fall" : "pill";
    get("change").textContent = percent.format(active.delta) + " تغییر";
    get("summary").textContent = "این هفته " + number(active.total) + " · هفتهٔ قبل " + number(active.previous);
    get("trend").replaceChildren();
    const labels = ["شنبه","یک‌ش","دو‌ش","سه‌ش","چهار‌ش","پنج‌ش","جمعه"];
    active.days.forEach((count, index) => {
        const point = document.createElement("div");
        point.className = "point";
        point.title = [active.name, labels[index], number(count)].join(" · ");
        point.style.height = 30 + 70 * count / Math.max(...active.days) + "%";
        point.innerHTML = number(count) + "<div></div><small>" + labels[index] + "</small>";
        get("trend").append(point);
    });
    get("stories").replaceChildren();
    active.stories.forEach((headline, index) => {
        const article = document.createElement("article");
        article.className = "story";
        article.innerHTML = "<small>نشریهٔ نمونهٔ " + number(index + 1) + "</small><div>" + headline + "</div>";
        get("stories").append(article);
    });
}
for (const key of Object.keys(filters)) get(key).onclick = () => { filter = key; render(); };
render();
