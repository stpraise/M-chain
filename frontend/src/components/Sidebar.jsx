import {
  Box,
  List,
  ListItemButton,
  ListItemText,
  Typography,
} from "@mui/material";

function Sidebar() {
  return (
    <Box
      sx={{
        width: 240,
        minHeight: "100vh",
        backgroundColor: "#1a1a1a",
        borderRight: "1px solid #333",
      }}
    >
      <Box p={3}>
        <Typography variant="h5" fontWeight="bold">
          Dashboard
        </Typography>
      </Box>

      <List>
        <ListItemButton>
          <ListItemText primary="Overview" />
        </ListItemButton>

        <ListItemButton>
          <ListItemText primary="Shares" />
        </ListItemButton>

        <ListItemButton>
          <ListItemText primary="Portfolio" />
        </ListItemButton>

        <ListItemButton>
          <ListItemText primary="Transactions" />
        </ListItemButton>
      </List>
    </Box>
  );
}

export default Sidebar;