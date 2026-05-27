import axiosInstance from "./axiosInstance";

export const purchaseShares = async (payload) => {
  const response = await axiosInstance.post(
    "investments/purchase/",
    payload
  );

  return response.data;
};