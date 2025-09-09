// scripts/deploy.js
const { ethers } = require("hardhat");

async function main() {
  const CanePricingFactory = await ethers.getContractFactory("CanePricing");

  console.log("Deploying CanePricing contract...");
  const canePricing = await CanePricingFactory.deploy();

  await canePricing.waitForDeployment();

  const contractAddress = await canePricing.getAddress();
  console.log("CanePricing contract deployed to:", contractAddress);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
