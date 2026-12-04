// Load before MathJax. The HTML already contains readable formulas as a fallback.
window.MathJax = {
    options: { enableMenu: false },
    startup: {
        typeset: false,
        async pageReady() {
            const math = window.MathJax;
            await math.startup.defaultPageReady();
            for (const formula of document.querySelectorAll('.paper-abstract [data-tex]')) {
                try {
                    const metrics = math.getMetricsFor(formula, false);
                    const output = await math.tex2svgPromise(formula.dataset.tex, metrics);
                    if (output.querySelector('svg') && !output.querySelector('[data-mml-node="merror"]')) {
                        formula.replaceChildren(output);
                    }
                } catch (error) {
                    console.warn('Could not typeset an abstract formula:', error);
                }
            }
        }
    }
};
