require ("@nomicfoundation/hardhat-toolbox");

module.exports = {
  solidity: "0.8.28",
  networks: {
    amoy: {
      url: "https://polygon-amoy.g.alchemy.com/v2/d9b4zXlDYRrw4dyIjaUFgaR-Qhh9wkQN",
      accounts: ["def40ff058a1a2f89c7fc9d35c840192e1eafcfebbd4c37d6c6e49d2c99a6058"]
    }
  }
};

//  account s: ["def40ff058a1a2f89c7fc9d35c840192e1eafcfebbd4c37d6c6e49d2c99a6058"] // No "0x" prefix