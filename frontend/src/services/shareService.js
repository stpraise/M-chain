import axiosInstance from "./axiosInstance";

export const getShares = async () => {
  const response = await axiosInstance.get("shares/");

  return response.data;
};