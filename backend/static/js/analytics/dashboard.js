document.addEventListener("DOMContentLoaded", function () {
  const dailyElement = document.getElementById("daily-data");
  const categoryElement = document.getElementById("category-data");
  const monthlyElement = document.getElementById("monthly-data");

  if (!dailyElement || !categoryElement || !monthlyElement) {
    console.error("グラフ用データがありません");
    return;
  }

  if (typeof Plotly === "undefined") {
    console.error("Plotlyが読み込まれていません");
    return;
  }

  const dailyData = JSON.parse(dailyElement.textContent);
  const categoryData = JSON.parse(categoryElement.textContent);
  const monthlyData = JSON.parse(monthlyElement.textContent);
  console.log({ dailyData, categoryData, monthlyData });

  const commonLayout = {
    autosize: true,
    paper_bgcolor: "rgba(0,0,0,0)",
    plot_bgcolor: "rgba(0,0,0,0)",
    font: { color: "#dee2e6" },
    margin: { l: 60, r: 30, t: 30, b: 60 },
  };

  const config = {
    responsive: true,
    displayModeBar: false,
  };

  const categoryColors = {
    food: "#ff6384",
    daily_goods: "#36a2eb",
    transportation: "#ffce56",
    utilities: "#4bc0c0",
    communication: "#9966ff",
  };

  const monthLabels = monthlyData.map((item) => {
    const [year, month] = item.month.split("-");
    return `${year}年${Number(month)}月`;
  });

  // ① 日別支出推移：カテゴリ別5系列

  const xDays = dailyData.map((item) => Number(item.day.slice(-2)));

  const dailyTraces = categoryData.map((category) => ({
    x: xDays,
    y: dailyData.map((item) => Number(item[category.value] || 0)),
    customdata: dailyData.map((item) => item.day),
    name: category.label,
    type: "scatter",
    mode: "lines+markers",
    connectgaps: false,
    line: {
      width: 2,
      color: categoryColors[category.value],
    },
    marker: { size: 5 },
    hovertemplate: "%{customdata}<br>%{y:,}円<extra>%{fullData.name}</extra>",
  }));

  Plotly.newPlot(
    "daily-expense-chart",
    dailyTraces,
    {
      ...commonLayout,
      xaxis: {
        title: "日付",
        dtick: 1,
        tickmode: "linear",
        tick0: 1,
        rangemode: "tozero",
        range: [0, dailyData.length + 1],
        gridcolor: "rgba(255,255,255,0.1)",
      },
      yaxis: {
        title: "支出金額（円）",
        rangemode: "tozero",
        tickformat: ",",
        gridcolor: "rgba(255,255,255,0.1)",
      },
    },
    config,
  );

  // ② カテゴリ別支出割合

  const activeCategories = categoryData.filter(
    (item) => Number(item.amount) > 0,
  );

  Plotly.newPlot(
    "category-expense-chart",
    [
      {
        labels: activeCategories.map((item) => item.label),
        values: activeCategories.map((item) => item.amount),
        type: "pie",
        hole: 0.55,
        textinfo: "label+percent",
        hovertemplate: "%{label}<br>%{value:,}円 (%{percent})<extra></extra>",
        marker: {
          colors: activeCategories.map((item) => categoryColors[item.value]),
        },
      },
    ],
    {
      ...commonLayout,
      showlegend: true,
      legend: { orientation: "h", y: -0.15 },
    },
    config,
  );

  // ③ 過去6か月の支出推移

  Plotly.newPlot(
    "monthly-expense-chart",
    [
      {
        x: monthLabels,
        y: monthlyData.map((item) => Number(item.total)),
        type: "bar",
        marker: { color: "#36a2eb" },
        hovertemplate: "%{x}<br>%{y:,}円<extra></extra>",
      },
    ],
    {
      ...commonLayout,
      xaxis: { title: "年月" },
      yaxis: {
        title: "支出金額（円）",
        rangemode: "tozero",
        tickformat: ",",
      },
    },
    config,
  );

  // ④ カテゴリ別・過去6か月の支出推移

  // ③ 過去6か月の支出推移（カテゴリ別積み上げ棒グラフ）

  const monthlyCategoryBarTraces = categoryData.map((category) => ({
    x: monthLabels,
    y: monthlyData.map((item) =>
      Number(item.category_totals?.[category.value] || 0),
    ),
    name: category.label,
    type: "bar",
    marker: {
      color: categoryColors[category.value],
    },
    hovertemplate: "%{x}<br>%{fullData.name}: %{y:,}円<extra></extra>",
  }));

  Plotly.newPlot(
    "monthly-expense-chart",
    monthlyCategoryBarTraces,
    {
      ...commonLayout,
      barmode: "stack",
      xaxis: {
        title: "年月",
        gridcolor: "rgba(255,255,255,0.1)",
      },
      yaxis: {
        title: "支出金額（円）",
        rangemode: "tozero",
        tickformat: ",",
        gridcolor: "rgba(255,255,255,0.1)",
      },
      showlegend: true,
      legend: {
        orientation: "h",
        y: -0.2,
      },
    },
    config,
  );
});
