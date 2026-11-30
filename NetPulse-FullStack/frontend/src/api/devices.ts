import { apiGet, apiSend } from "./client";

export type DeviceStatus = "online" | "offline";
export type DeviceType = "router" | "switch" | "server";

export interface Device {
  device_id: string;
  name: string;
  device_type: DeviceType;
  ip_address: string;
  status: DeviceStatus;
  location?: string | null;
}

export interface DeviceCreate {
  device_id: string;
  name: string;
  device_type: DeviceType;
  ip_address: string;
  status: DeviceStatus;
  location?: string;
}

export interface Health {
  status: string;
}

export const getHealth = () => apiGet<Health>("/health");
export const listDevices = () => apiGet<Device[]>("/devices");
export const createDevice = (device: DeviceCreate) =>
  apiSend<Device>("/devices", "POST", device);
export const updateDeviceStatus = (
  deviceId: string,
  status: DeviceStatus,
) =>
  apiSend<Device>(
    `/devices/${encodeURIComponent(deviceId)}/status`,
    "PATCH",
    { status },
  );
