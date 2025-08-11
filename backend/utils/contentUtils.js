function checkContent(text) {
  return new Promise((resolve) => {
    resolve({
      safe: true,
      probability: 0.0,
      message: "Content checking is disabled",
    });
  });
}

module.exports = checkContent;
