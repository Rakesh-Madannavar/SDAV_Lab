# Discrete Probability Distributions — AIML Lab

An interactive educational web application for studying discrete probability distributions.

## Modules

- Binomial Distribution
- Poisson Distribution
- Geometric Distribution

## Features

- Interactive parameter inputs
- PMF calculations
- CDF calculations
- Mean, variance, standard deviation, second moment and skewness
- Dynamic PMF bar graphs
- Input validation
- Responsive design
- No external libraries required

## Project Structure

```text
discrete-probability-lab/
├── index.html
├── css/
│   └── styles.css
├── js/
│   ├── app.js
│   ├── math-utils.js
│   ├── binomial.js
│   ├── poisson.js
│   └── geometric.js
├── README.md
└── LICENSE
```

## Run Locally

Simply open `index.html` in a modern web browser.

For GitHub Pages:

1. Upload the project files to a GitHub repository.
2. Open **Settings → Pages**.
3. Select **Deploy from a branch**.
4. Select the `main` branch and `/ (root)`.
5. Save and open the generated GitHub Pages URL.

## Default Examples

### Binomial

- n = 20
- p = 0.35
- k = 7

### Poisson

- λ = 4
- k = 4

### Geometric

- p = 0.25
- k = 4

## License

MIT License. See `LICENSE` for details.
