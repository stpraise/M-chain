import { Box } from "@mui/material";

import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";


function DashboardLayout({ children }) {
  return (
    <Box sx={{ display: "flex" }}>
      <Sidebar />

      <Box sx={{ flexGrow: 1 }}>
        <Navbar />

        <Box p={3}>
          {children}
        </Box>
      </Box>
    </Box>   
  );
  <SharesTable shares={shares} />
}

export default DashboardLayout;