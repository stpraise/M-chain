import {
  Card,
  CardContent,
  Grid,
  Typography,
} from "@mui/material";

import DashboardLayout from "../layouts/DashboardLayout";

import { useEffect, useState } from "react";

import SharesTable from "../components/SharesTable";

import { getShares } from "../services/shareService";

function DashboardPage() {
  // State
  const [shares, setShares] = useState([]);
  const [loading, setLoading] = useState(true);

  // Fetch shares from backend
  useEffect(() => {
    const fetchShares = async () => {
      try {
        const data = await getShares();

        setShares(data.results);
      } catch (error) {
        console.error(error);
      } finally {
        setLoading(false);
      }
    };

    fetchShares();
  }, []);

  // Loading state
  if (loading) {
    return <Typography>Loading...</Typography>;
  }

  return (
    <DashboardLayout>
      <Typography variant="h4" mb={4}>
        Investment Overview
      </Typography>

      <Grid container spacing={3}>
        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6">
                Total Investment
              </Typography>

              <Typography variant="h4">
                KES 120,000
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6">
                Shares Owned
              </Typography>

              <Typography variant="h4">
                480
              </Typography>
            </CardContent>
          </Card>
        </Grid>

        <Grid item xs={12} md={4}>
          <Card>
            <CardContent>
              <Typography variant="h6">
                Portfolio Value
              </Typography>

              <Typography variant="h4">
                KES 150,000
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <SharesTable shares={shares} />
    </DashboardLayout>
  );
}

export default DashboardPage;