import {
  AppBar,
  Box,
  Toolbar,
  Typography,
} from "@mui/material";

function Navbar() {
  return (
    <AppBar
      position="static"
      sx={{
        backgroundColor: "#1e1e1e",
      }}
    >
      <Toolbar>
        <Typography variant="h6">
          M-SugarChain
        </Typography>

        <Box sx={{ flexGrow: 1 }} />
      </Toolbar>
    </AppBar>
  );
}

export default Navbar;