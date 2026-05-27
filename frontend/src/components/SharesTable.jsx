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

function SharesTable({ shares }) {
  return (
    <TableContainer component={Paper} sx={{ mt: 4 }}>
      <Typography variant="h6" p={2}>
        Available Shares
      </Typography>

      <Table>
        <TableHead>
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
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </TableContainer>
  );
}

export default SharesTable;