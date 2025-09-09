// SPDX-License-Identifier: MIT
pragma solidity: "0.8.28";

contract CanePricing {
    address public admin;
    uint public basePrice;

    constructor(uint _basePrice) {
        admin = msg.sender;
        basePrice = _basePrice;
    }

    function updatePrice(uint newPrice) public {
        require(msg.sender == admin, "Only admin can update.");
        basePrice = newPrice;
    }

    function getPrice() public view returns (uint) {
        return basePrice;
    }
}