import { Box, Button, Typography } from "@mui/material";

import { useContext } from "react";

import { AuthContext } from "../contexts/AuthContext";

function DashboardPage() {
  const { logout } = useContext(AuthContext);

  return (
    <Box p={4}>
      <Typography variant="h3" mb={3}>
        Dashboard
      </Typography>

      <Button
        variant="contained"
        color="error"
        onClick={logout}
      >
        Logout
      </Button>
    </Box>
  );
}

export default DashboardPage;