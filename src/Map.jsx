import React, { useEffect } from "react";
import { MapContainer, Marker, Popup, TileLayer, useMap } from "react-leaflet";
import L from "leaflet";
import CustomMarker from "./custom-marker";

const yellowIcon = L.divIcon({
  className: 'yellow-marker',
  html: '<div style="background-color: yellow; width: 20px; height: 20px; border-radius: 50%; border: 2px solid black;"></div>',
  iconSize: [20, 20],
  iconAnchor: [10, 10]
});

function MapContent({ center, places }) {
  const map = useMap();

  useEffect(() => {
    if (center) {
      map.flyTo(center, 13);
    }
  }, [center, map]);

  return (
    <>
      <CustomMarker position={center}>
        <Popup>
          This is a popup
        </Popup>
      </CustomMarker>
      {places.map(p => (
        <Marker key={p.id} position={[p.lat, p.lon]} icon={yellowIcon}>
          <Popup>{p.name} ({p.type})</Popup>
        </Marker>
      ))}
    </>
  );
}

export default function Map({ center, places }) {
  return (
    <MapContainer center={center} zoom={13} scrollWheelZoom={false}>
      <TileLayer
        attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
        url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
      />
      <MapContent center={center} places={places} />
    </MapContainer>
  );
}