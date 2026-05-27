import {
  Box,
  Button,
  Modal,
  TextField,
  Typography,
} from "@mui/material";

import { useState } from "react";

import { purchaseShares } from "../services/investmentService";

function PurchaseModal({
  open,
  handleClose,
  share,
}) {
  const [quantity, setQuantity] = useState("");

  const handlePurchase = async () => {
    try {
      await purchaseShares({
        share_id: share.id,
        quantity,
      });

      alert("Purchase successful");

      handleClose();
    } catch (error) {
      console.error(error);

      alert("Purchase failed");
    }
  };

  return (
    <Modal open={open} onClose={handleClose}>
      <Box
        sx={{
          width: 400,
          backgroundColor: "#1e1e1e",
          p: 4,
          borderRadius: 2,
          margin: "100px auto",
        }}
      >
        <Typography variant="h5" mb={3}>
          Buy Shares
        </Typography>

        <Typography mb={2}>
          {share?.name}
        </Typography>

        <TextField
          fullWidth
          label="Quantity"
          type="number"
          value={quantity}
          onChange={(e) =>
            setQuantity(e.target.value)
          }
          sx={{ mb: 3 }}
        />

        <Button
          fullWidth
          variant="contained"
          onClick={handlePurchase}
        >
          Purchase
        </Button>
      </Box>
    </Modal>
  );
}

export default PurchaseModal;