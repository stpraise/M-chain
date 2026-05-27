import {
  Paper,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from "@mui/material";

import { Button } from "@mui/material";

import { useState } from "react";

import PurchaseModal from "./PurchaseModal";

function SharesTable({ shares }) {
  const [selectedShare, setSelectedShare] =
  useState(null);

const [open, setOpen] = useState(false);

const handleOpen = (share) => {
  setSelectedShare(share);

  setOpen(true);
};

const handleClose = () => {
  setOpen(false);
};
  return (
    <TableContainer component={Paper} sx={{ mt: 4 }}>
      <Typography variant="h6" p={2}>
        Available Shares
      </Typography>

      <Table>
        <TableHead>
          <TableCell>Action</TableCell>
          <TableRow>
            <TableCell>Name</TableCell>
            <TableCell>Total Shares</TableCell>
            <TableCell>Available Shares</TableCell>
            <TableCell>Price Per Share</TableCell>
          </TableRow>
        </TableHead>

        <TableBody>
          {shares.map((share) => (
            <TableRow key={share.id}>
              <TableCell>{share.name}</TableCell>

              <TableCell>
                {share.total_shares}
              </TableCell>

              <TableCell>
                {share.available_shares}
              </TableCell>

              <TableCell>
                KES {share.price_per_share}
              </TableCell>
                            <Button
               variant="contained"
               onClick={() => handleOpen(share)}
               >
                 Buy
               </Button>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </TableContainer>
  );
  <PurchaseModal
  open={open}
  handleClose={handleClose}
  share={selectedShare}
/>
}

export default SharesTable;