import {
  Box,
  Card,
  CardContent,
  Grid,
  Typography,
} from "@mui/material";

import DashboardLayout from "../layouts/DashboardLayout";

function DashboardPage() {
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
    </DashboardLayout>
  );
}

export default DashboardPage;